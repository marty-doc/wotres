# holiday_ops.gui.server_events.recruit_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/holiday_ops.gui.server_events.recruit_helper
- **Objects:** 135
- **Updated:** 2026-12-02 11:19:40

## Objects

### holiday_ops.gui.server_events.recruit_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/server_events/recruit_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DEFAULT_HO_GIRL", 
    "ENDLESS_TOKEN_TIME", 
    "HOTokenRecruitInfo", 
    "HO_SOURCE_GROUP", 
    "R", 
    "RES_ICONS", 
    "YEARS_INFO", 
    "_DefaultHOGirlInfo", 
    "_ObtainedHOGirlInfo", 
    "_TokenRecruitInfo", 
    "_getDefaultHOGirl", 
    "_getObtainedHOGirl", 
    "absolute_import", 
    "backport", 
    "getHORecruitInfo", 
    "getRecruitInfo", 
    "tankmen"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.DEFAULT_HO_GIRL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template::true:ny27_girl_1:210063:::brotherhood:100:ny27defaultGirl:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getSpecialIcon"
  ], 
  "bases": [
    "gui.server_events.recruit_helper._TokenRecruitInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.HO_SOURCE_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ny27defaultGirl

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, File System and Packages

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFullUserName", 
    "getSpecialIcon"
  ], 
  "bases": [
    "holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo.getFullUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._ObtainedHOGirlInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_TokenRecruitInfo__freeSkills", 
    "_TokenRecruitInfo__parseTankmanData", 
    "_getCrewCustomName", 
    "_getFreeSkillsForDescr", 
    "_getSkillsForDescr", 
    "getDescription", 
    "getEventName", 
    "getFullUserNameByNation", 
    "getHowToGetInfo", 
    "getIconByNation", 
    "getLabel"
  ], 
  "bases": [
    "gui.server_events.recruit_helper._BaseRecruitInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._TokenRecruitInfo__parseTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getCrewCustomName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getFreeSkillsForDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getSkillsForDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getFullUserNameByNation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getHowToGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getIconByNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._getDefaultHOGirl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper._getObtainedHOGirl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.getHORecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.recruit_helper.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- holiday_ops.gui.server_events.recruit_helper - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo - **INHERITS** -> gui.server_events.recruit_helper._TokenRecruitInfo (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo.getSpecialIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getResource (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterNation (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTokenImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getMapPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getLevelIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getFilterLevel (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getNationFlag (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper.RES_ICONS - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._ObtainedHOGirlInfo - **INHERITS** -> holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo - **INHERITS** -> holiday_ops.gui.server_events.recruit_helper.HOTokenRecruitInfo (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo.getFullUserName (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._DefaultHOGirlInfo.getSpecialIcon (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **INHERITS** -> gui.server_events.recruit_helper._BaseRecruitInfo (Runtime class __bases__)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getHowToGetInfo (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getFreeSkillsForDescr (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getCrewCustomName (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._TokenRecruitInfo__parseTankmanData (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getDescription (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getIconByNation (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo._getSkillsForDescr (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getLabel (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getEventName (Runtime class dictionary)
- holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> holiday_ops.gui.server_events.recruit_helper._TokenRecruitInfo.getFullUserNameByNation (Runtime class dictionary)