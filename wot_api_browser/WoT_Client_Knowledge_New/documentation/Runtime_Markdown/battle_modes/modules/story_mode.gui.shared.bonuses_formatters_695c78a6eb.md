# story_mode.gui.shared.bonuses_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.shared.bonuses_formatters
- **Objects:** 124
- **Updated:** 2026-12-02 11:23:01

## Objects

### story_mode.gui.shared.bonuses_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/shared/bonuses_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BONUS_ORDER", 
    "CurtailingAwardsComposer", 
    "PreformattedBonus", 
    "R", 
    "RES_ICONS", 
    "StoryModeBonusesAwardsComposer", 
    "TOOLTIPS_CONSTANTS", 
    "_IMG_PATH_PREFIX", 
    "absolute_import", 
    "backport", 
    "getImgPath", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._isMergeAllow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer.getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.PreformattedBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getFormattedLabel", 
    "getHighlightIcon", 
    "getHighlightType", 
    "getImage", 
    "getOverlayIcon", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.server_events.awards_formatters._PreformattedBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getFormattedLabel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getOverlayIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.PreformattedBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.R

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

### story_mode.gui.shared.bonuses_formatters.RES_ICONS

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

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_bonusesSortFunction", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer._bonusesSortFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.shared.bonuses_formatters._IMG_PATH_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

img://gui

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### story_mode.gui.shared.bonuses_formatters.getImgPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

## Relationships

- story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer._bonusesSortFunction (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer._packBonuses (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.StoryModeBonusesAwardsComposer._packBonus (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.bonuses_formatters.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getResource (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.RES_ICONS - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.shared.bonuses_formatters - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.PreformattedBonus - **INHERITS** -> gui.server_events.awards_formatters._PreformattedBonus (Runtime class __bases__)
- story_mode.gui.shared.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getFormattedLabel (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getHighlightType (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getHighlightIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getOverlayIcon (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getOverlayType (Runtime class dictionary)
- story_mode.gui.shared.bonuses_formatters.PreformattedBonus - **DECLARES_METHOD** -> story_mode.gui.shared.bonuses_formatters.PreformattedBonus.getImage (Runtime class dictionary)