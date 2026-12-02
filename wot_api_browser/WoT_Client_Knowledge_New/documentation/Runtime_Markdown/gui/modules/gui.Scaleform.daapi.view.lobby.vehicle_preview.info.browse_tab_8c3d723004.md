# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab
- **Objects:** 137
- **Updated:** 2026-12-02 11:02:30

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/browse_tab.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "Currency", 
    "IItemsCache", 
    "OFFER_CHANGED_EVENT", 
    "R", 
    "RES_ICONS", 
    "VEHICLE_PREVIEW", 
    "VehiclePreviewBrowseTab", 
    "VehiclePreviewBrowseTabMeta", 
    "_MAX_LENGTH_FULL_DESCRIPTION_NO_KPI", 
    "_MAX_LENGTH_FULL_DESCRIPTION_WITH_KPI", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "icons", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.OFFER_CHANGED_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offerChanged

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "BUYINGPANEL_ALERTLABEL", 
    "BUYINGPANEL_AVAILABLEFORWOTPLUS", 
    "BUYINGPANEL_BUYBTN_LABEL_BUY", 
    "BUYINGPANEL_BUYBTN_LABEL_BUYITEMPACK", 
    "BUYINGPANEL_BUYBTN_LABEL_EXCHANGE", 
    "BUYINGPANEL_BUYBTN_LABEL_FORCOINSOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_FREEOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OFFSPRING", 
    "BUYINGPANEL_BUYBTN_LABEL_RENT", 
    "BUYINGPANEL_BUYBTN_LABEL_RESEARCH", 
    "BUYINGPANEL_BUYBTN_LABEL_RESTORE", 
    "BUYINGPANEL_BUYBTN_LABEL_TOBOXES", 
    "BUYINGPANEL_COLLECTIBLE_NOTRESEARCHEDVEHICLESWARNING", 
    "BUYINGPANEL_COMPENSATION", 
    "BUYINGPANEL_COMPENSATION_BODY", 
    "BUYINGPANEL_CUSTOMOFFER_BUY", 
    "BUYINGPANEL_CUSTOMOFFER_RESEARCH", 
    "BUYINGPANEL_FROMBOXES_FULLLABEL", 
    "BUYINGPANEL_FROMBOXES_HIGHLIGHTENLABEL", 
    "BUYINGPANEL_FROMBOXES_LABEL", 
    "BUYINGPANEL_FRONTLINEPACK_COUPONLABEL", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_ACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE_ADD_DISCOUNT", 
    "BUYINGPANEL_LABEL", 
    "BUYINGPANEL_NOTRESEARCHEDVEHICLEWARNING", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_CREDITS", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_GOLD", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_BODY", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_CYCLESLEFT", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_TIMELEFT", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_LABEL_ENUM", 
    "BUYINGPANEL_OFFER_RENT_LABEL_SEASON", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_NAME_ENUM", 
    "BUYINGPANEL_OFFER_RENT_NAME_SEASON", 
    "BUYINGPANEL_OFFER_RENT_TITLE_FRONTLINE_ORDINAL", 
    "BUYINGPANEL_PERSONALTRADEIN_TITLE", 
    "BUYINGPANEL_PRESENT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_CURRENTLEVEL", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_REWIND_ENABLE_TEXT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_TEXT", 
    "BUYINGPANEL_STYLE_BUTTON_BUY", 
    "BUYINGPANEL_STYLE_CAPTION_USERMONEY", 
    "BUYINGPANEL_STYLE_DESCRIPTION_MAXLEVEL", 
    "BUYINGPANEL_STYLE_DESCRIPTION_NONPROGRESSION", 
    "BUYINGPANEL_STYLE_DESCRIPTION_WAITING", 
    "BUYINGPANEL_STYLE_STATUS_1", 
    "BUYINGPANEL_STYLE_STATUS_2", 
    "BUYINGPANEL_TRADEINLABEL", 
    "BUYINGPANEL_TRADEIN_EXPIRED", 
    "BUYINGPANEL_TRADEIN_FOOTERNOTE", 
    "BUYINGPANEL_TRADEIN_INVALIDTRADEOFFVEHICLE", 
    "BUYINGPANEL_TRADEIN_NOTAVAILABLETRADEOFFVEHICLES", 
    "BUYINGPANEL_TRADEIN_PERSONALTRADEOFFPRICETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICEFREETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICETEXT", 
    "BUYINGPANEL_UNIQUEVEHICLELABEL", 
    "DISCLAIMER", 
    "DISCLAIMER_BUTTON", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERS", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERSMAINREWARD", 
    "HEADER_BACKBTN_DESCRLABEL_BLUEPRINTSEXCHANGE", 
    "HEADER_BACKBTN_DESCRLABEL_CLANSUPPLY", 
    "HEADER_BACKBTN_DESCRLABEL_COLLECTIONS", 
    "HEADER_BACKBTN_DESCRLABEL_ENUM", 
    "HEADER_BACKBTN_DESCRLABEL_EVENTPROGRESSION", 
    "HEADER_BACKBTN_DESCRLABEL_FRONTLINE", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON_POST", 
    "HEADER_BACKBTN_DESCRLABEL_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_PERSONALAWARDS", 
    "HEADER_BACKBTN_DESCRLABEL_RANKED", 
    "HEADER_BACKBTN_DESCRLABEL_REFERRALPROGRAM", 
    "HEADER_BACKBTN_DESCRLABEL_RESEARCHTREE", 
    "HEADER_BACKBTN_DESCRLABEL_RESOURCEWELL", 
    "HEADER_BACKBTN_DESCRLABEL_SHOP", 
    "HEADER_BACKBTN_DESCRLABEL_SKILLTREEPRESTIGE", 
    "HEADER_BACKBTN_DESCRLABEL_STORAGE", 
    "HEADER_BACKBTN_DESCRLABEL_VEHICLECOMPARE", 
    "HEADER_BACKBTN_LABEL", 
    "HEADER_CLOSEBTN_LABEL", 
    "HEADER_TITLE", 
    "HERO_HEADER_TITLE", 
    "INFOPANEL_COLLECTIBLE_DESC", 
    "INFOPANEL_COLLECTIBLE_TITLE", 
    "INFOPANEL_LEVEL", 
    "INFOPANEL_PREMIUM_BONSTEXT", 
    "INFOPANEL_PREMIUM_BONSTITLE", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTEXT", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTITLE", 
    "INFOPANEL_PREMIUM_CREDITSMULTIPLIER", 
    "INFOPANEL_PREMIUM_CREDITSTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTITLE", 
    "INFOPANEL_PREMIUM_FREEEXPMULTIPLIER", 
    "INFOPANEL_PREMIUM_FREEEXPTEXT", 
    "INFOPANEL_PREMIUM_NOCREWTRANSFERPENALTYTEXT", 
    "INFOPANEL_PREMIUM_RESERVETEXT", 
    "INFOPANEL_PREMIUM_RESERVETITLE", 
    "INFOPANEL_TAB_BROWSE_NAME", 
    "INFOPANEL_TAB_CREWINFO_LOCKTITLE", 
    "INFOPANEL_TAB_CREWINFO_NAME", 
    "INFOPANEL_TAB_ELITEFACTSHEET_INFO", 
    "INFOPANEL_TAB_ELITEFACTSHEET_TITLE", 
    "INFOPANEL_TAB_FACTSHEET_NAME", 
    "INFOPANEL_TAB_LISTDESC_CREW", 
    "INFOPANEL_TAB_LISTDESC_CREWEQUIPS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLSEQUIPS", 
    "INFOPANEL_TAB_MODULES_NAME", 
    "INFOPANEL_TAB_MODULES_UNLOCKABLEMODULES", 
    "MODULESPANEL_LABEL", 
    "MODULESPANEL_NOMODULESOPTIONS", 
    "MODULESPANEL_STATUS_TEXT", 
    "MODULESPANEL_TITLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_LABEL_BUY", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_NOTENOUGHFUNDS", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_SERVICEUNAVAILABLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_UNAVAILABLE", 
    "SHOWCASESTYLEBUYING_BOUGHTMSG", 
    "SHOWCASESTYLEBUYING_NOVEHICLEMSG", 
    "SHOWCASESTYLEBUYING_OUTOFTIMEMSG", 
    "SHOWCASESTYLEBUYING_TIMEREMAINING_DESC", 
    "TOPPANEL_TAB_BASEVEHICLE_VEHICLE", 
    "TOPPANEL_TAB_PERSONALNUMBERVEHICLE_STYLE", 
    "TOPPANEL_TAB_STYLE", 
    "TOPPANEL_TAB_VEHICLE", 
    "getBackBtnLabel", 
    "getOfferLabel", 
    "getOfferName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getBackBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getOfferLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclePreviewBrowseTab__isFrontlineCreditsOffer", 
    "_VehiclePreviewBrowseTab__onOfferChanged", 
    "_dispose", 
    "_populate", 
    "_update", 
    "itemsCache", 
    "onDisclaimerClick", 
    "setActiveOffer", 
    "setActiveState", 
    "setHeroTank", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewBrowseTabMeta.VehiclePreviewBrowseTabMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._VehiclePreviewBrowseTab__isFrontlineCreditsOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._VehiclePreviewBrowseTab__onOfferChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.onDisclaimerClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setActiveOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHeroTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "onDisclaimerClick", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.onDisclaimerClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab._MAX_LENGTH_FULL_DESCRIPTION_NO_KPI

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab._MAX_LENGTH_FULL_DESCRIPTION_WITH_KPI

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

280

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewBrowseTabMeta.VehiclePreviewBrowseTabMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.onDisclaimerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setHeroTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._VehiclePreviewBrowseTab__onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._VehiclePreviewBrowseTab__isFrontlineCreditsOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setActiveOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTab.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.onDisclaimerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VehiclePreviewBrowseTabMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getBackBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getOfferLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.VEHICLE_PREVIEW.getOfferName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.browse_tab - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)