# gui.Scaleform.waiting_worker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.waiting_worker
- **Objects:** 102
- **Updated:** 2026-12-02 11:03:48

## Objects

### gui.Scaleform.waiting_worker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/waiting_worker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IAppFactory", 
    "IWaitingWidget", 
    "IWaitingWorker", 
    "R", 
    "TransitionMode", 
    "VIEW_ALIAS", 
    "WaitingTransition", 
    "WaitingWorker", 
    "_WaitingTask", 
    "_logger", 
    "absolute_import", 
    "events", 
    "findFirst", 
    "g_eventBus", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.APP_NAME_SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.waiting_worker.IAppFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "createBattle", 
    "createLobby", 
    "destroy", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "getApp", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getWaitingWorker", 
    "goToBattleLoading", 
    "goToBattlePage", 
    "goToLobby", 
    "goToLogin", 
    "handleKey", 
    "hasApp", 
    "hideBattle", 
    "hideLobby", 
    "loadBattlePage", 
    "reloadLobbyPackages", 
    "showBattle", 
    "showLobby", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.createBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.goToBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.goToBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.goToLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.goToLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.hasApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.hideBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.hideLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.loadBattlePage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.reloadLobbyPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.waiting_worker.IAppFactory.showBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IAppFactory.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IAppFactory"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cancelCallback", 
    "hideWaiting", 
    "setBackgroundImage", 
    "setCallback", 
    "showWaiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.waiting_worker.IWaitingWidget.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWidget"
}

### gui.Scaleform.waiting_worker.IWaitingWidget.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWidget"
}

### gui.Scaleform.waiting_worker.IWaitingWidget.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWidget"
}

### gui.Scaleform.waiting_worker.IWaitingWidget.setCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWidget"
}

### gui.Scaleform.waiting_worker.IWaitingWidget.showWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWidget"
}

### gui.Scaleform.waiting_worker.IWaitingWorker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "cancelCallback", 
    "close", 
    "getSuspendedWaitingTask", 
    "getWaitingTask", 
    "getWaitingView", 
    "hide", 
    "isResumeLocked", 
    "isSuspended", 
    "isWaitingShown", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.waiting_worker.IWaitingWorker.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.getSuspendedWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.getWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBlocking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

### gui.Scaleform.waiting_worker.IWaitingWorker.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.isWaitingShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.IWaitingWorker.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.IWaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.Scaleform.waiting_worker.TransitionMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "PERMANENT_MESSAGE", 
    "SHOW_BACKGROUND", 
    "TRIGGER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.waiting_worker.VIEW_ALIAS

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

### gui.Scaleform.waiting_worker.WaitingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_WaitingTransition__onAppResolutionChanged", 
    "_WaitingTransition__setupBackground", 
    "afterCreate", 
    "beforeDelete", 
    "hideWaiting", 
    "isInTransitionMode", 
    "setTransitionMode", 
    "settingsCore", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta", 
    "skeletons.gui.app_loader.IWaitingWidget"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingTransition._WaitingTransition__onAppResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingTransition._WaitingTransition__setupBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingTransition.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingTransition.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingTransition.hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingTransition.isInTransitionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingTransition"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingTransition.setTransitionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingTransition"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingTransition.showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_WaitingWorker__appFactory", 
    "_WaitingWorker__blocking", 
    "_WaitingWorker__closeTransitionInLobby", 
    "_WaitingWorker__isShown", 
    "_WaitingWorker__nonBlocking", 
    "_WaitingWorker__onAppDestroyed", 
    "_WaitingWorker__onAppInitialized", 
    "_WaitingWorker__onBlockingWaitingDisposed", 
    "_WaitingWorker__onNonBlockingWaitingDisposed", 
    "_WaitingWorker__onViewLoaded", 
    "_WaitingWorker__resumeLockers", 
    "_WaitingWorker__suspendStack", 
    "_WaitingWorker__swtichTransitionToTriggerMode", 
    "_WaitingWorker__transition", 
    "_WaitingWorker__transitionMessageID", 
    "_WaitingWorker__waitingStack", 
    "_hasAlwaysOnTopWaiting", 
    "_hasBlockingWaiting", 
    "_hideWaiting", 
    "_insertToStack", 
    "_showWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaitingTask", 
    "getWaitingTask", 
    "getWaitingView", 
    "hide", 
    "isResumeLocked", 
    "isSuspended", 
    "isWaitingShown", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "start", 
    "stop", 
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IWaitingWorker"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__closeTransitionInLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nonBlocking, blocking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onAppDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onAppInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onBlockingWaitingDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onNonBlockingWaitingDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

### gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__swtichTransitionToTriggerMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._hasAlwaysOnTopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._hasBlockingWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._insertToStack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker._showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.waiting_worker.WaitingWorker.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.getSuspendedWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.getWaitingTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBlocking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

### gui.Scaleform.waiting_worker.WaitingWorker.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.isWaitingShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker.WaitingWorker.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker.WaitingWorker"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_WaitingTask__backgroundImage", 
    "_WaitingTask__interruptCallbacks", 
    "_WaitingTask__isAlwaysOnTop", 
    "_WaitingTask__isBlocking", 
    "_WaitingTask__messageID", 
    "_WaitingTask__showBg", 
    "_WaitingTask__softStart", 
    "addInterruptCallback", 
    "backgroundImage", 
    "clear", 
    "interrupt", 
    "isAlwaysOnTop", 
    "isBlocking", 
    "isSoftStart", 
    "messageID", 
    "showBg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask.addInterruptCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interruptCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.waiting_worker._WaitingTask.backgroundImage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask.interrupt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask.isAlwaysOnTop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask.isBlocking

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask.isSoftStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask.messageID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._WaitingTask.showBg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.waiting_worker._WaitingTask"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.waiting_worker._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.waiting_worker.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.waiting_worker.WaitingTransition - **INHERITS** -> gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.waiting_worker.WaitingTransition - **INHERITS** -> gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta (Runtime class __bases__)
- gui.Scaleform.waiting_worker.WaitingTransition - **INHERITS** -> skeletons.gui.app_loader.IWaitingWidget (Runtime class __bases__)
- gui.Scaleform.waiting_worker.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingTransition.afterCreate (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingTransition.isInTransitionMode (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingTransition.showWaiting (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingTransition.setTransitionMode (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingTransition._WaitingTransition__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingTransition.beforeDelete (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingTransition.hideWaiting (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingTransition - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingTransition._WaitingTransition__setupBackground (Runtime class dictionary)
- gui.Scaleform.waiting_worker - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.waiting_worker.IAppFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.loadBattlePage (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.handleKey (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.goToBattlePage (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.attachCursor (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.createLobby (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.hideLobby (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.showBattle (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.hideBattle (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.hasApp (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.goToLogin (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.detachCursor (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.showLobby (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.goToBattleLoading (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.syncCursor (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.destroyLobby (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.getApp (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.createBattle (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.destroy (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.goToLobby (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IAppFactory - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IAppFactory.destroyBattle (Runtime class dictionary)
- gui.Scaleform.waiting_worker.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.waiting_worker._WaitingTask - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_PROPERTY** -> gui.Scaleform.waiting_worker._WaitingTask.showBg (Runtime property descriptor)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_PROPERTY** -> gui.Scaleform.waiting_worker._WaitingTask.isBlocking (Runtime property descriptor)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker._WaitingTask.clear (Runtime class dictionary)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker._WaitingTask.addInterruptCallback (Runtime class dictionary)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_PROPERTY** -> gui.Scaleform.waiting_worker._WaitingTask.isAlwaysOnTop (Runtime property descriptor)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_PROPERTY** -> gui.Scaleform.waiting_worker._WaitingTask.messageID (Runtime property descriptor)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker._WaitingTask.interrupt (Runtime class dictionary)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_PROPERTY** -> gui.Scaleform.waiting_worker._WaitingTask.backgroundImage (Runtime property descriptor)
- gui.Scaleform.waiting_worker._WaitingTask - **DECLARES_PROPERTY** -> gui.Scaleform.waiting_worker._WaitingTask.isSoftStart (Runtime property descriptor)
- gui.Scaleform.waiting_worker.TransitionMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.waiting_worker.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.waiting_worker.IWaitingWorker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.cancelCallback (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.suspend (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.rollback (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.show (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.snapshort (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.close (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.hide (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.getWaitingTask (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.resume (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.isSuspended (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.isWaitingShown (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWorker.getWaitingView (Runtime class dictionary)
- gui.Scaleform.waiting_worker - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.waiting_worker.IWaitingWidget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.waiting_worker.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWidget.cancelCallback (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWidget.setCallback (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWidget.showWaiting (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWidget.setBackgroundImage (Runtime class dictionary)
- gui.Scaleform.waiting_worker.IWaitingWidget - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.IWaitingWidget.hideWaiting (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **INHERITS** -> skeletons.gui.app_loader.IWaitingWorker (Runtime class __bases__)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.cancelCallback (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.suspend (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.rollback (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._hasAlwaysOnTopWaiting (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.show (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._hideWaiting (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.stop (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.snapshort (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._showWaiting (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__closeTransitionInLobby (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.close (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__swtichTransitionToTriggerMode (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.isWaitingShown (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.hide (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.getWaitingTask (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.getWaitingView (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.resume (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.isSuspended (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._insertToStack (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onAppDestroyed (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.start (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onBlockingWaitingDisposed (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onNonBlockingWaitingDisposed (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._hasBlockingWaiting (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.waiting_worker.WaitingWorker - **DECLARES_METHOD** -> gui.Scaleform.waiting_worker.WaitingWorker._WaitingWorker__onAppInitialized (Runtime class dictionary)
- gui.Scaleform.waiting_worker.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.waiting_worker - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.waiting_worker - **IMPORTS** -> BigWorld (Runtime module namespace reference)