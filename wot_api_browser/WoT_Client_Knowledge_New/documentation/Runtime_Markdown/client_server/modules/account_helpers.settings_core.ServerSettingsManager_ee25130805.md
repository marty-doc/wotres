# account_helpers.settings_core.ServerSettingsManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.settings_core.ServerSettingsManager
- **Objects:** 144
- **Updated:** 2026-12-02 10:57:16

## Objects

### account_helpers.settings_core.ServerSettingsManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/settings_core/ServerSettingsManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE_KEYS", 
    "BATTLE_MATTERS_KEYS", 
    "CONST_CONTAINER", 
    "CONTOUR", 
    "GAME_EXTENDED_2", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "HINT_STORAGE_KEY_MAPPING", 
    "ISettingsCache", 
    "LIMITED_UI_KEY", 
    "LIMITED_UI_SPAM_OFF", 
    "LIMITED_UI_STORAGES", 
    "LIMITED_UI_STORAGES_ALL", 
    "LIMITED_UI_STORAGES_BY_TYPE", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LuiRuleTypes", 
    "NewYearStorageKeys", 
    "OnceOnlyHints", 
    "PM_TUTOR_FIELDS", 
    "PersonalMission3", 
    "PersonalMission4", 
    "ReferralProgram", 
    "SETTINGS_SECTIONS", 
    "SPGAim", 
    "ServerSettingsManager", 
    "UI_STORAGE_KEYS", 
    "VERSION", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "chain", 
    "dependency", 
    "longToInt32", 
    "migrateToVersion", 
    "namedtuple", 
    "settings_constants", 
    "updateBattlePassSettings", 
    "viewitems", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ADVANCED_ACHIEVEMENTS_STORAGE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "EARNING_TIMESTAMP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.BATTLE_MATTERS_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "QUESTS_SHOWN", 
    "QUEST_PROGRESS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.CONTOUR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CONTOUR_IMPENETRABLE_ZONE", 
    "CONTOUR_PENETRABLE_ZONE", 
    "ENHANCED_CONTOUR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.GAME_EXTENDED_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gameExtData2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

guiStartBehavior

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.GuiSettingsBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.LIMITED_UI_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LIMITED_UI

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.LIMITED_UI_SPAM_OFF

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AP_ZONE_HINT", 
    "BLUEPRINTS_BUTTON", 
    "C11N_PROGRESSION_HINT", 
    "DOG_TAG_HINT", 
    "LOBBY_HEADER_COUNTERS_MISSIONS", 
    "LOBBY_HEADER_COUNTERS_PM_OPERATIONS", 
    "LOBBY_HEADER_COUNTERS_PROFILE", 
    "LOBBY_HEADER_COUNTERS_STORE", 
    "MISSIONS_MARATHON_VIEW", 
    "MODERNIZE_SETUP_HINT", 
    "MODE_SELECTOR_WIDGET_BTN_HINT", 
    "OFFER_BANNER_WINDOW", 
    "ORDER", 
    "PROFILE_HOF", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PR_HANGAR_HINT", 
    "REFERRAL_BTN_COUNTER", 
    "SESSION_STATS", 
    "TECH_TREE_EVENTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.LuiRuleTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "NOVICE", 
    "PERMANENT", 
    "VERSIONED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.NewYearStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BOOL_FLAGS", 
    "NY_INTRO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.PM_TUTOR_FIELDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FIRST_ENTRY_AWARDS_SHOWN", 
    "INITIAL_FAL_COUNT", 
    "MULTIPLE_FAL_SHOWN", 
    "ONE_FAL_SHOWN", 
    "PM2_MULTIPLE_FAL_SHOWN", 
    "PM2_ONE_FAL_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.PersonalMission3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHECKED_PM3_POINTS", 
    "INTRO", 
    "INTRO_OP_10", 
    "INTRO_OP_8", 
    "INTRO_OP_9", 
    "LAST_FULL_COMPLETED_OP", 
    "PART_NO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.PersonalMission4

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CHECKED_PM4_POINTS", 
    "INTRO_OP_11", 
    "OPERATION_SHOWN", 
    "PART_NO", 
    "PM_BANNER_ANIMATION_KEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ReferralProgram

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "VIEWED_REFERRAL_PROGRAM_SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.SETTINGS_SECTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.SPGAim

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 104, 
  "attribute_names": [
    "AIM_MAPPING", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_PASS", 
    "CONTACTS", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "GAME", 
    "GRAPHICS", 
    "Offset", 
    "QUESTS_PROGRESS", 
    "SCORE_PANEL", 
    "SECTIONS", 
    "SENIORITY_AWARDS", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "Section", 
    "_MAX_AUTO_RELOAD_HIGHLIGHTS_COUNT", 
    "_MAX_AUTO_SHOOT_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_ACCURACY_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_GUN_HIGHLIGHTS_COUNT", 
    "_MAX_ROCKET_ACCELERATION_HIGHLIGHTS_COUNT", 
    "_MAX_TURBOSHAFT_HIGHLIGHTS_COUNT", 
    "_MAX_TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "_ServerSettingsManager__checkUIHighlights", 
    "_buildAimSettings", 
    "_buildMarkersSettings", 
    "_buildSectionSettings", 
    "_extractValue", 
    "_hasKeyInSection", 
    "_mapValues", 
    "_setSettingsSections", 
    "_updateToVersion", 
    "applySettings", 
    "checkAutoReloadHighlights", 
    "checkAutoShootHighlights", 
    "checkDualAccuracyHighlights", 
    "checkDualGunHighlights", 
    "checkRocketAccelerationHighlights", 
    "checkTurboshaftHighlights", 
    "checkTwinGunHighlights", 
    "getAdvancedAchievementsEarningTimestamp", 
    "getAimSetting", 
    "getBPStorage", 
    "getBattleMattersQuestProgress", 
    "getBattleMattersQuestWasShowed", 
    "getDisableAnimTooltipFlag", 
    "getLastFullCompletedPM3OperationID", 
    "getLimitedUIProgress", 
    "getMarkersSetting", 
    "getNewYearStorage", 
    "getOnceOnlyHintsSetting", 
    "getOnceOnlyHintsSettings", 
    "getPM3InstalledVehDetails", 
    "getPM4InstalledVehDetails", 
    "getPersonalMission3Data", 
    "getPersonalMission4Data", 
    "getSection", 
    "getSectionSettings", 
    "getSections", 
    "getSessionStatsSettings", 
    "getSetting", 
    "getUIStorage", 
    "getUIStorage2", 
    "getVersion", 
    "getViewedReferralProgramSeason", 
    "isLimitedUICompleted", 
    "saveInBPStorage", 
    "saveInNewYearStorage", 
    "saveInUIStorage", 
    "saveInUIStorage2", 
    "setAdvancedAchievementsEarningTimestamp", 
    "setAimSettings", 
    "setBattleMattersQuestProgress", 
    "setBattleMattersQuestWasShowed", 
    "setDisableAnimTooltipFlag", 
    "setHintTutorialState", 
    "setLimitedUICompleted", 
    "setLimitedUIGroupProgress", 
    "setMarkersSettings", 
    "setOnceOnlyHintsSettings", 
    "setPM3VehDetailInstalled", 
    "setPM4OperationFirstEntrance", 
    "setPM4VehDetailInstalled", 
    "setPersonalMission3Data", 
    "setPersonalMission4Data", 
    "setQuestProgressSettings", 
    "setSectionSettings", 
    "setSections", 
    "setSessionStatsSettings", 
    "setSettings", 
    "setViewedReferralProgramSeason", 
    "settingsCache", 
    "updateBPStorageData", 
    "updateIsHintTutorial", 
    "updateUIStorageCounter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.BATTLE_BORDER_MAP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.BATTLE_COMM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.BATTLE_EVENTS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.BATTLE_PASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.CONTACTS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.CONTROLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.DAMAGE_INDICATOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.DAMAGE_LOG

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.GAME

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.GRAPHICS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.Offset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Offset(offset, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.QUESTS_PROGRESS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SCORE_PANEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SENIORITY_AWARDS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SESSION_STATS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SITUATIONAL_PERKS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SOUND

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.Section

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Section(masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._ServerSettingsManager__checkUIHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, maxVal, increase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildAimSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildMarkersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._extractValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, storedValue, default, masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._hasKeyInSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._mapValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, storingValue, masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._setSettingsSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._updateToVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkAutoReloadHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkAutoShootHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkDualAccuracyHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkDualGunHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkRocketAccelerationHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicle Physics and Movement, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkTurboshaftHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkTwinGunHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getAimSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBPStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBattleMattersQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBattleMattersQuestWasShowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getDisableAnimTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getLastFullCompletedPM3OperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getLimitedUIProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storageIdx, offset, ruleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getMarkersSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getNewYearStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getOnceOnlyHintsSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getOnceOnlyHintsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPM3InstalledVehDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPM4InstalledVehDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPersonalMission3Data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPersonalMission4Data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSessionStatsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getUIStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getUIStorage2

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getViewedReferralProgramSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.isLimitedUICompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInBPStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInNewYearStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInUIStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInUIStorage2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setAimSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setBattleMattersQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastSeenProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setBattleMattersQuestWasShowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setDisableAnimTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setHintTutorialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint, hintSeen, tutorialSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setLimitedUICompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setLimitedUIGroupProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setMarkersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setOnceOnlyHintsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM3VehDetailInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM4OperationFirstEntrance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM4VehDetailInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPersonalMission3Data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPersonalMission4Data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setQuestProgressSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sections, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSessionStatsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setViewedReferralProgramSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateBPStorageData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateIsHintTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateUIStorageCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.UI_STORAGE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

VERSION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.chain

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.chain"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.chain"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.longToInt32

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.migrateToVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.updateBattlePassSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.ServerSettingsManager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- account_helpers.settings_core.ServerSettingsManager.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.chain - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.chain.from_iterable (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.chain - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.chain.next (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.SPGAim - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.ReferralProgram - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.LuiRuleTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.NewYearStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.PersonalMission4 - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.ADVANCED_ACHIEVEMENTS_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.PersonalMission3 - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkTurboshaftHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.BATTLE_EVENTS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.DAMAGE_INDICATOR (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSessionStatsSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.GRAPHICS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.BATTLE_PASS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkDualGunHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.GAME (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getUIStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setOnceOnlyHintsSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateBPStorageData (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getNewYearStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildAimSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBattleMattersQuestProgress (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM4VehDetailInstalled (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._extractValue (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPersonalMission4Data (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPM3InstalledVehDetails (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInNewYearStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.isLimitedUICompleted (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkRocketAccelerationHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkDualAccuracyHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.Offset (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._setSettingsSections (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPersonalMission3Data (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getDisableAnimTooltipFlag (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SITUATIONAL_PERKS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getVersion (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getLastFullCompletedPM3OperationID (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPersonalMission4Data (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setMarkersSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setBattleMattersQuestWasShowed (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getAimSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBPStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setQuestProgressSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.DAMAGE_LOG (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._mapValues (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SESSION_STATS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SENIORITY_AWARDS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.applySettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SOUND (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInUIStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSessionStatsSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._ServerSettingsManager__checkUIHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.Section (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getOnceOnlyHintsSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInBPStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInUIStorage2 (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getViewedReferralProgramSeason (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildMarkersSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getLimitedUIProgress (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSections (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkAutoReloadHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setLimitedUIGroupProgress (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPM4InstalledVehDetails (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkAutoShootHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setLimitedUICompleted (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setDisableAnimTooltipFlag (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.SCORE_PANEL (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setBattleMattersQuestProgress (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSections (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getMarkersSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setViewedReferralProgramSeason (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setAimSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setHintTutorialState (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSection (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateUIStorageCounter (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getOnceOnlyHintsSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.BATTLE_COMM (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM4OperationFirstEntrance (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.CONTACTS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM3VehDetailInstalled (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getUIStorage2 (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkTwinGunHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.CONTROLS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPersonalMission3Data (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.BATTLE_BORDER_MAP (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.QUESTS_PROGRESS (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._hasKeyInSection (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._updateToVersion (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateIsHintTutorial (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBattleMattersQuestWasShowed (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.getIterator (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.hasValue (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.ALL (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.hasKey (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.UI_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.update (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getVersion (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setVersion (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_PROPERTY** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.settings (Runtime property descriptor)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.clear (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.isSynced (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.init (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache - **DECLARES_METHOD** -> account_helpers.settings_core.ServerSettingsManager.ISettingsCache.delSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager - **IMPORTS** -> weakref (Runtime module namespace reference)
- account_helpers.settings_core.ServerSettingsManager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.settings_core.ServerSettingsManager.BATTLE_MATTERS_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.PM_TUTOR_FIELDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.LIMITED_UI_SPAM_OFF - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.CONTOUR - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)