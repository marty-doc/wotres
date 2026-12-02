# gui.Scaleform.daapi.view.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common
- **Objects:** 37
- **Updated:** 2026-12-02 11:00:54

## Objects

### gui.Scaleform.daapi.view.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ButtonDialog", 
    "CommonDialogsHandler", 
    "CommonPackageBusinessHandler", 
    "ComponentSettings", 
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ShowDialogEvent", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "battle_royale", 
    "common_constants", 
    "filter_contexts", 
    "filter_popover", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "keybord_helpers", 
    "report_bug", 
    "settings", 
    "shared", 
    "vehicle_carousel", 
    "waiting_transitions"
  ]
}

### gui.Scaleform.daapi.view.common.ButtonDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_callHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
  ]
}

### gui.Scaleform.daapi.view.common.ButtonDialog._callHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.ButtonDialog"
}

### gui.Scaleform.daapi.view.common.CommonDialogsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CommonDialogsHandler__loadButtonDialog", 
    "_CommonDialogsHandler__loadSimpleDialog", 
    "_CommonDialogsHandler__loadSimpleDialogView"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.common.CommonDialogsHandler._CommonDialogsHandler__loadButtonDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.CommonDialogsHandler"
}

### gui.Scaleform.daapi.view.common.CommonDialogsHandler._CommonDialogsHandler__loadSimpleDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.CommonDialogsHandler"
}

### gui.Scaleform.daapi.view.common.CommonDialogsHandler._CommonDialogsHandler__loadSimpleDialogView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, meta, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.CommonDialogsHandler"
}

### gui.Scaleform.daapi.view.common.CommonPackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.common.ComponentSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.common.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.GroupedViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.common.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.common.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.common.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.common.ShowDialogEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "SHOW_BUTTON_DLG", 
    "SHOW_CHECK_BOX_DIALOG", 
    "SHOW_CONFIRM_BOOSTER", 
    "SHOW_CONFIRM_C11N_BUY_DIALOG", 
    "SHOW_CONFIRM_C11N_SELL_DIALOG", 
    "SHOW_CONFIRM_MODULE", 
    "SHOW_CONFIRM_ORDER_DIALOG", 
    "SHOW_CYBER_SPORT_DIALOG", 
    "SHOW_EXCHANGE_DIALOG", 
    "SHOW_EXCHANGE_DIALOG_MODAL", 
    "SHOW_ICON_DIALOG", 
    "SHOW_ICON_PRICE_DIALOG", 
    "SHOW_PM_CONFIRMATION_DIALOG", 
    "SHOW_SIMPLE_DLG", 
    "SHOW_SYSTEM_MESSAGE_DIALOG", 
    "SHOW_USE_AWARD_SHEET_DIALOG"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.common.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.common.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.common.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.common.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.CommonPackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.waiting_transitions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.battle_royale (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.ComponentSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.vehicle_carousel (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.ButtonDialog - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.ButtonDialog - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.ButtonDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.ShowDialogEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.filter_contexts (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.shared (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.CommonDialogsHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.CommonDialogsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.CommonDialogsHandler._CommonDialogsHandler__loadButtonDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.CommonDialogsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.CommonDialogsHandler._CommonDialogsHandler__loadSimpleDialogView (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.CommonDialogsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.CommonDialogsHandler._CommonDialogsHandler__loadSimpleDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.keybord_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.filter_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.common_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.ViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.common - **IMPORTS** -> gui.Scaleform.daapi.view.common.report_bug (Runtime module namespace reference)