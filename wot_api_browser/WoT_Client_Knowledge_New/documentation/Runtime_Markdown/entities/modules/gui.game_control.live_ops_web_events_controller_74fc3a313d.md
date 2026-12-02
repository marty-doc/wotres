# gui.game_control.live_ops_web_events_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.live_ops_web_events_controller
- **Objects:** 167
- **Updated:** 2026-12-02 11:05:22

## Objects

### gui.game_control.live_ops_web_events_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/live_ops_web_events_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "Configs", 
    "Enum", 
    "Event", 
    "EventManager", 
    "EventState", 
    "ILiveOpsWebEventsController", 
    "ILobbyContext", 
    "LIVE_OPS_WEB_EVENTS_COUNTERS", 
    "LIVE_OPS_WEB_EVENTS_UI_FLAGS", 
    "LiveOpsWebEventsController", 
    "Notifiable", 
    "QUESTS_ALIASES", 
    "SimpleNotifier", 
    "_LOW_QUALITY_PRESETS", 
    "absolute_import", 
    "caches", 
    "dependency", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.game_control.live_ops_web_events_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.game_control.live_ops_web_events_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### gui.game_control.live_ops_web_events_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Configs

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.live_ops_web_events_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.EventState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_ACTIVE", 
    "POST_EVENT", 
    "PRE_EVENT", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.EventState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.EventState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.canShowEventsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventUniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.getEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.getIsFirstEventEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isEntryPointSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isHighQualityPreset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.markEventEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.markEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.postEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.preEventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.previousEventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.live_ops_web_events_controller.LIVE_OPS_WEB_EVENTS_COUNTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

liveOpsWebEventsCounters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LIVE_OPS_WEB_EVENTS_UI_FLAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

liveOpsWebEventsUIFlags

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_LiveOpsWebEventsController__clear", 
    "_LiveOpsWebEventsController__getEventState", 
    "_LiveOpsWebEventsController__getTimeNow", 
    "_LiveOpsWebEventsController__getTimerDelta", 
    "_LiveOpsWebEventsController__lobbyContext", 
    "_LiveOpsWebEventsController__onServerSettingsChange", 
    "_LiveOpsWebEventsController__resetTimer", 
    "_LiveOpsWebEventsController__timerUpdate", 
    "_LiveOpsWebEventsController__updateSavedTab", 
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "fini", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "init", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "skeletons.gui.game_control.ILiveOpsWebEventsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getEventState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getTimeNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getTimerDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__resetTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__updateSavedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.canShowEventsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.canShowHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventUniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.getEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.getIsFirstEventEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isEntryPointSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isHighQualityPreset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.markEventEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.markEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.postEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.preEventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.previousEventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.live_ops_web_events_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.live_ops_web_events_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.live_ops_web_events_controller.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.live_ops_web_events_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.live_ops_web_events_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.live_ops_web_events_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

## Relationships

- gui.game_control.live_ops_web_events_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.EventState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.EventState - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.EventState._member_type_ (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **INHERITS** -> skeletons.gui.game_control.ILiveOpsWebEventsController (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.fini (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__updateSavedTab (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__timerUpdate (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__clear (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getTimeNow (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.init (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__onServerSettingsChange (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getEventState (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__getTimerDelta (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onDisconnected (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.onLobbyInited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController._LiveOpsWebEventsController__resetTimer (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.LiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.Enum - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Enum - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.live_ops_web_events_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.live_ops_web_events_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.Configs - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.live_ops_web_events_controller - **IMPORTS** -> gui.server_events.caches (Runtime module namespace reference)
- gui.game_control.live_ops_web_events_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.live_ops_web_events_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.live_ops_web_events_controller.Event - **DECLARES_METHOD** -> gui.game_control.live_ops_web_events_controller.Event.clear (Runtime class dictionary)