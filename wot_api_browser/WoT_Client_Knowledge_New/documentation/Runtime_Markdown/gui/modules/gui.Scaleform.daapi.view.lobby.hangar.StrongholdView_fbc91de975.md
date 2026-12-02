# gui.Scaleform.daapi.view.lobby.hangar.StrongholdView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.StrongholdView
- **Objects:** 61
- **Updated:** 2026-12-02 11:01:25

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/StrongholdView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IBrowserController", 
    "LOG_ERROR", 
    "LobbySubView", 
    "STRONGHOLD_ADS_SOUND_SPACE", 
    "STRONGHOLD_SOUND_SPACE", 
    "StrongholdAdsView", 
    "StrongholdView", 
    "StrongholdViewMeta", 
    "TYPE_CHECKING", 
    "VIEW_ALIAS", 
    "WebView", 
    "absolute_import", 
    "adisp_process", 
    "createStrongholdsWebHandlers", 
    "dependency", 
    "events", 
    "getStrongholdUrl", 
    "showHangar"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.STRONGHOLD_ADS_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.STRONGHOLD_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdAdsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "webHandlers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdAdsView.webHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdAdsView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_StrongholdView__close", 
    "_StrongholdView__loadBrowser", 
    "_StrongholdView__onError", 
    "_StrongholdView__showBrowser", 
    "_StrongholdView__updateSkipEscape", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "browserCtrl", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.StrongholdViewMeta.StrongholdViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__loadBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__onError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__updateSkipEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skipEscape)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView.onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView.viewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_loadBrowserS", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta.as_loadBrowserS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta.onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta.viewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_WebView__browserCtrl", 
    "_WebView__handleBrowserClose", 
    "_WebView__loadBrowser", 
    "_WebView__loadBrowserAS", 
    "_WebView__showBrowser", 
    "_WebView__updateSkipEscape", 
    "_dispose", 
    "_getUrl", 
    "_onError", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_refresh", 
    "getBackUrl", 
    "getBrowser", 
    "onCloseBtnClick", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize", 
    "webHandlers", 
    "webHandlersReplacements"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__handleBrowserClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__loadBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__loadBrowserAS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__updateSkipEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skipEscape)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._onError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.getBackUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.onCloseBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.onEscapePress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.viewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.webHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.webHandlersReplacements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView"
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.createStrongholdsWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (onBrowserOpen=, onBrowserClose=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.getStrongholdUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (urlName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdAdsView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdAdsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdAdsView.webHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.IBrowserController.delBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **INHERITS** -> gui.Scaleform.daapi.view.meta.StrongholdViewMeta.StrongholdViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__updateSkipEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._StrongholdView__close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta.as_loadBrowserS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.StrongholdViewMeta.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **INHERITS** -> gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__loadBrowserAS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._getUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__updateSkipEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.webHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.onCloseBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.getBackUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._WebView__handleBrowserClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.StrongholdView.WebView.webHandlersReplacements (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.StrongholdView - **IMPORTS** -> BigWorld (Runtime module namespace reference)