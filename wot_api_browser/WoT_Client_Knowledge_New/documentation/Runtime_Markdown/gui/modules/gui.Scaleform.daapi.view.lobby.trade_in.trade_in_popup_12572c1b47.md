# gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:17

## Objects

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_popup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "Currency", 
    "DIALOGS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITradeInController", 
    "RES_ICONS", 
    "SortableDAAPIDataProvider", 
    "TradeInPopup", 
    "TradeInPopupMeta", 
    "Vehicle", 
    "_INACCESSIBLE_FOR_TRADE_STATES", 
    "_TradeInDataProvider", 
    "absolute_import", 
    "dependency", 
    "makeTooltip", 
    "makeVehicleBasicVO", 
    "packHeaderColumnData", 
    "packItemActionTooltipData", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TradeInPopup__fillDP", 
    "_TradeInPopup__initControls", 
    "_TradeInPopup__onResync", 
    "_dispose", 
    "_populate", 
    "itemsCache", 
    "onSelectVehicle", 
    "onWindowClose", 
    "tradeIn"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__fillDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__initControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__onResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup.onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getDPS", 
    "as_setInitDataS", 
    "onSelectVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.as_getDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_TradeInDataProvider__makeVO", 
    "_TradeInDataProvider__rebuildMapping", 
    "_getItemPriceActionData", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getSelectedIdx", 
    "pyGetSelectedIdx", 
    "pySortOn", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._TradeInDataProvider__makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._TradeInDataProvider__rebuildMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._getItemPriceActionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changedVehsCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider"
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.packHeaderColumnData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopupMeta.onSelectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._TradeInDataProvider__makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._TradeInDataProvider__rebuildMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup._TradeInDataProvider._getItemPriceActionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup - **INHERITS** -> gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__onResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__fillDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup.onSelectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.TradeInPopup._TradeInPopup__initControls (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trade_in.trade_in_popup.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)