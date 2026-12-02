# last_stand.gui.ls_account_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.ls_account_settings
- **Objects:** 76
- **Updated:** 2026-12-02 11:21:10

## Objects

### last_stand.gui.ls_account_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/ls_account_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "AccountSettingsKeys", 
    "AmmoPanelSwitchPreset", 
    "CURRENT_REALM", 
    "Configs", 
    "DifficultyLevel", 
    "absolute_import", 
    "clearNewStatusUnlockLevel", 
    "deepcopy", 
    "getFirstNewStatusUnlockLevel", 
    "getSettings", 
    "isSoundPlayed", 
    "setAwardUnlockedLevel", 
    "setChatFirstSeen", 
    "setNewStatusUnlockLevel", 
    "setSettings", 
    "setSoundPlayed", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### last_stand.gui.ls_account_settings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### last_stand.gui.ls_account_settings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### last_stand.gui.ls_account_settings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.AmmoPanelSwitchPreset

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PRESET_1", 
    "PRESET_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

### last_stand.gui.ls_account_settings.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.Configs"
}

**Additional Topics:** Resources and Configuration, User Interface, XML and Game Configuration

### last_stand.gui.ls_account_settings.DifficultyLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.DifficultyLevel._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_account_settings.DifficultyLevel"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.clearNewStatusUnlockLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.getFirstNewStatusUnlockLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.isSoundPlayed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, difficultyLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.setAwardUnlockedLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.setChatFirstSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.gui.ls_account_settings.setNewStatusUnlockLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level, status)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.setSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.setSoundPlayed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, difficultyLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.ls_account_settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- last_stand.gui.ls_account_settings.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.ls_account_settings.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.ls_account_settings.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AmmoPanelSwitchPreset - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.ls_account_settings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setManualData (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._getValue (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setCounters (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.clearCache (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getCounters (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._readSection (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getFilter (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.convert (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setFilter (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getManualData (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings._setValue (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.ls_account_settings.AccountSettings - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand.gui.ls_account_settings.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.ls_account_settings.Configs - **DECLARES_METHOD** -> last_stand.gui.ls_account_settings.Configs._member_type_ (Runtime class dictionary)