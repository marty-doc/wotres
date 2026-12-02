# gui.shared.close_confiramtor_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.close_confiramtor_helper
- **Objects:** 52
- **Updated:** 2026-12-02 11:16:24

## Objects

### gui.shared.close_confiramtor_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/close_confiramtor_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CloseConfirmatorsHelper", 
    "EVENT_BUS_SCOPE", 
    "ILobbyContext", 
    "LeavePrbAction", 
    "R", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "adisp", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_CloseConfirmatorsHelper__closeConfirmator", 
    "_CloseConfirmatorsHelper__confirmEvent", 
    "_CloseConfirmatorsHelper__confirmHeaderNavigation", 
    "_CloseConfirmatorsHelper__confirmPlatoonCreation", 
    "_addPlatoonCreationConfirmator", 
    "_deletePlatoonCreationConfirmator", 
    "_lobbyContext", 
    "getRestrictedEvents", 
    "getRestrictedGuiImplViews", 
    "getRestrictedSfViews", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.getRestrictedEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.getRestrictedGuiImplViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.getRestrictedSfViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, closeConfirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.close_confiramtor_helper.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.close_confiramtor_helper.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.close_confiramtor_helper.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.close_confiramtor_helper.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.close_confiramtor_helper.LeavePrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.close_confiramtor_helper.VIEW_ALIAS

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

**Additional Topics:** User Interface

### gui.shared.close_confiramtor_helper.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.close_confiramtor_helper.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.close_confiramtor_helper - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.shared.close_confiramtor_helper - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.shared.close_confiramtor_helper.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.getRestrictedEvents (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.stop (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.getRestrictedGuiImplViews (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.start (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper.getRestrictedSfViews (Runtime class dictionary)
- gui.shared.close_confiramtor_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.close_confiramtor_helper.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.close_confiramtor_helper.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.update (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.close_confiramtor_helper.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.close_confiramtor_helper.ILobbyContext - **DECLARES_METHOD** -> gui.shared.close_confiramtor_helper.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.close_confiramtor_helper.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.shared.close_confiramtor_helper.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)