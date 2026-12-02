# story_mode.account_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.account_settings
- **Objects:** 89
- **Updated:** 2026-12-02 11:22:51

## Objects

### story_mode.account_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/account_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AccountSettings", 
    "EXTENSION_NAME", 
    "KEY_NOTIFICATIONS", 
    "MissionId", 
    "_DEFAULT_EVENT_NAME", 
    "_DEFAULT_EVENT_SETTINGS", 
    "_DEFAULT_SETTINGS", 
    "_ENTRY_POINT_ANIMATION_SEEN_ID_KEY", 
    "_EVENT_ENTRY_POINT_SHOWN_KEY", 
    "_EVENT_VISITED_KEY", 
    "_NEWBIE_ADVERTISING_SCREEN_SEEN_KEY", 
    "_NEW_MISSION_SEEN_ID_KEY", 
    "_UNLOCKED_TASKS_SHOWN_KEY", 
    "_WELCOME_SCREEN_SEEN_KEY", 
    "_getEventName", 
    "_getEventSettings", 
    "_setEventSettings", 
    "_setExtensionSettings", 
    "absolute_import", 
    "getEventEntryPointShown", 
    "getEventVisited", 
    "getMissionNewSeenId", 
    "getNewbieEntryPointAnimationSeenId", 
    "init", 
    "isNewbieAdvertisingScreenSeen", 
    "isUnlockedTaskShown", 
    "isWelcomeScreenSeen", 
    "setEventEntryPointShown", 
    "setEventVisited", 
    "setMissionNewSeenId", 
    "setNewbieAdvertisingScreenSeen", 
    "setNewbieEntryPointAnimationSeenId", 
    "setUnlockedTaskShown", 
    "setWelcomeScreenSeen", 
    "settingsSchema", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### story_mode.account_settings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### story_mode.account_settings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### story_mode.account_settings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### story_mode.account_settings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### story_mode.account_settings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### story_mode.account_settings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.EXTENSION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.KEY_NOTIFICATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

notifications

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### story_mode.account_settings.MissionId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.MissionId._member_type_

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
  "owner_class": "story_mode.account_settings.MissionId"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### story_mode.account_settings._DEFAULT_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode_event

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._ENTRY_POINT_ANIMATION_SEEN_ID_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

entry_point_animation_seen_id

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._EVENT_ENTRY_POINT_SHOWN_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

event_entry_point_shown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._EVENT_VISITED_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

event_visited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._NEWBIE_ADVERTISING_SCREEN_SEEN_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newbie_advertising_screen_seen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._NEW_MISSION_SEEN_ID_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

new_mission_seen_id

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._UNLOCKED_TASKS_SHOWN_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

unlocked_tasks_shown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._WELCOME_SCREEN_SEEN_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

welcome_screen_seen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._getEventName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._getEventSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._setEventSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings._setExtensionSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.getEventEntryPointShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.getEventVisited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.getMissionNewSeenId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.getNewbieEntryPointAnimationSeenId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.isNewbieAdvertisingScreenSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.isUnlockedTaskShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.isWelcomeScreenSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.setEventEntryPointShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.setEventVisited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.setMissionNewSeenId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.setNewbieAdvertisingScreenSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.setNewbieEntryPointAnimationSeenId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.setUnlockedTaskShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.account_settings.setWelcomeScreenSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- story_mode.account_settings.MissionId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.account_settings.MissionId - **DECLARES_METHOD** -> story_mode.account_settings.MissionId._member_type_ (Runtime class dictionary)
- story_mode.account_settings - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.account_settings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setManualData (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._getValue (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setCounters (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.clearCache (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getCounters (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._readSection (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getFilter (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setSettings (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.convert (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getSettings (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setFilter (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getManualData (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings._setValue (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- story_mode.account_settings.AccountSettings - **DECLARES_METHOD** -> story_mode.account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)