# gui.game_control.mapbox_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.mapbox_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:24

## Objects

### gui.game_control.mapbox_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/mapbox_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "AccountSettings", 
    "AsyncReturn", 
    "BigWorld", 
    "BrokenPromiseError", 
    "Configs", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "IEventsCache", 
    "IGlobalListener", 
    "ILobbyContext", 
    "IMapboxController", 
    "ISystemMessages", 
    "IWebController", 
    "MAPBOX_PROGRESSION", 
    "MapData", 
    "MapboxCompleteSurveyCtx", 
    "MapboxController", 
    "MapboxProgressionCtx", 
    "MapboxProgressionDataProvider", 
    "MapboxSettingsManager", 
    "MapboxSurveyManager", 
    "Notifiable", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "PrimeTimeStatus", 
    "ProgressionData", 
    "QUESTS_ALIASES", 
    "QUEUE_TYPE", 
    "RewardData", 
    "SELECTOR_BATTLE_TYPES", 
    "SeasonProvider", 
    "SelectorBattleTypesUtils", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_LAST_PERIOD", 
    "_RESTART_PROGRESSION_DELAY", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "await_callback", 
    "caches", 
    "convertTimeFromISO", 
    "dependency", 
    "formatMapboxBonuses", 
    "iteritems", 
    "logging", 
    "mapbox_helpers", 
    "namedtuple", 
    "partial", 
    "prb_getters", 
    "random", 
    "server_settings", 
    "setBattleTypeAsUnknown", 
    "showBrowserOverlayView", 
    "showMapboxIntro", 
    "showMapboxPrimeTimeWindow", 
    "showMapboxSurvey", 
    "time_utils", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.mapbox_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.mapbox_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.mapbox_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.mapbox_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.game_control.mapbox_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.mapbox_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.mapbox_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.Configs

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.mapbox_controller.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.mapbox_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.mapbox_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.mapbox_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.mapbox_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.mapbox_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.mapbox_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.mapbox_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MAPBOX_PROGRESSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mapbox_progression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MapData(progress, total, passed)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "passed", 
    "progress", 
    "total"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MapData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MapData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapData.passed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapData.progress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapData.total

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.MapData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getRequestType", 
    "getSurveyData", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.getSurveyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxProgressionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxProgressionCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Security and Validation

### gui.game_control.mapbox_controller.MapboxProgressionCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_MapboxProgressionDataProvider__eventsCache", 
    "_MapboxProgressionDataProvider__getProgressionRestartTimeWithRandomDelay", 
    "_MapboxProgressionDataProvider__isShuttingDown", 
    "_MapboxProgressionDataProvider__isStarted", 
    "_MapboxProgressionDataProvider__isSyncing", 
    "_MapboxProgressionDataProvider__lobbyContext", 
    "_MapboxProgressionDataProvider__mapboxCtrl", 
    "_MapboxProgressionDataProvider__onServerSettingsChanged", 
    "_MapboxProgressionDataProvider__onSyncCompleted", 
    "_MapboxProgressionDataProvider__progressionData", 
    "_MapboxProgressionDataProvider__randomRestartProgressionDelay", 
    "_MapboxProgressionDataProvider__request", 
    "_MapboxProgressionDataProvider__restartNotifier", 
    "_MapboxProgressionDataProvider__timerUpdate", 
    "_MapboxProgressionDataProvider__webCtrl", 
    "fini", 
    "forceUpdateProgressData", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getRestartTimer", 
    "getTimer", 
    "init", 
    "onProgressionDataUpdated", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__getProgressionRestartTimeWithRandomDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getRestartTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxProgressionDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxProgressionDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.MapboxSettingsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MapboxSettingsManager__settings", 
    "addVisitedMap", 
    "clearSettings", 
    "getPrevBattlesPlayed", 
    "isMapVisited", 
    "setPrevBattlesPlayed", 
    "start", 
    "stop", 
    "storeCycle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.MapboxSettingsManager.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.MapboxSettingsManager.clearSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.MapboxSettingsManager.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.MapboxSettingsManager.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.MapboxSettingsManager.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.MapboxSettingsManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.MapboxSettingsManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.MapboxSettingsManager.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive, cycleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSettingsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### gui.game_control.mapbox_controller.MapboxSurveyManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_MapboxSurveyManager__clearSavedAnswers", 
    "_MapboxSurveyManager__currentQuestionIdx", 
    "_MapboxSurveyManager__findQuestionToShow", 
    "_MapboxSurveyManager__isShownAllQuestions", 
    "_MapboxSurveyManager__mapId", 
    "_MapboxSurveyManager__processLinkedAnswers", 
    "_MapboxSurveyManager__questions", 
    "_MapboxSurveyManager__surveyData", 
    "_MapboxSurveyManager__surveyGroup", 
    "canContinue", 
    "clearSurvey", 
    "fini", 
    "getCurrentQuestionIdx", 
    "getMapId", 
    "getNextQuestion", 
    "getPreviousQuestion", 
    "getQuestion", 
    "getSelectedAnswers", 
    "getSurveyData", 
    "getSurveyGroup", 
    "getTotalQuestionsCount", 
    "resetSurvey", 
    "saveAnswers", 
    "startSurvey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__clearSavedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionsGlobalIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__findQuestionToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__isShownAllQuestions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__processLinkedAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData, question, newAnswers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.mapbox_controller.MapboxSurveyManager.canContinue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.clearSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.getCurrentQuestionIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxSurveyManager.getMapId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.getNextQuestion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxSurveyManager.getPreviousQuestion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxSurveyManager.getQuestion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxSurveyManager.getSelectedAnswers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.getSurveyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.getSurveyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.getTotalQuestionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.MapboxSurveyManager.resetSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.saveAnswers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questionId, answers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.MapboxSurveyManager.startSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.MapboxSurveyManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.ProgressionData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ProgressionData(surveys, rewards, minRank, totalBattles, nextSubstage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "minRank", 
    "nextSubstage", 
    "rewards", 
    "surveys", 
    "totalBattles"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.ProgressionData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.ProgressionData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ProgressionData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.ProgressionData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ProgressionData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.ProgressionData.minRank

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.ProgressionData.nextSubstage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.ProgressionData.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.ProgressionData.surveys

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.ProgressionData.totalBattles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.ProgressionData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.QUESTS_ALIASES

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.mapbox_controller.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.mapbox_controller.RewardData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RewardData(bonusList, status)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusList", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.RewardData.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.mapbox_controller.RewardData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.mapbox_controller.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider._ALERT_DATA_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider._SeasonProvider__getNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.mapbox_controller.SeasonProvider._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider._getAlertBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider._getAllPeripheryIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider._getHostList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider._hasPrimeStatusServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### gui.game_control.mapbox_controller.SeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_control.mapbox_controller.SeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.mapbox_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SimpleNotifier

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.mapbox_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.mapbox_controller.VIEW_ALIAS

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.mapbox_controller._LAST_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller._RESTART_PROGRESSION_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### gui.game_control.mapbox_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.mapbox_controller.convertTimeFromISO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.formatMapboxBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reward)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.setBattleTypeAsUnknown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.showMapboxIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (closeCallback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.showMapboxPrimeTimeWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.mapbox_controller.showMapboxSurvey

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.mapbox_controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.game_control.mapbox_controller.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.mapbox_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.mapbox_controller - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.game_control.mapbox_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.mapbox_controller.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.isEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.isActive (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.showSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.IMapboxController - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.IMapboxController.surveyManager (Runtime property descriptor)
- gui.game_control.mapbox_controller - **IMPORTS** -> random (Runtime module namespace reference)
- gui.game_control.mapbox_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.stop (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__getProgressionRestartTimeWithRandomDelay (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getTimer (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__onSyncCompleted (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getRestartTimer (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__request (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.getProgressionData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.start (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionDataProvider - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionDataProvider._MapboxProgressionDataProvider__timerUpdate (Runtime class dictionary)
- gui.game_control.mapbox_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.ISystemMessages - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.mapbox_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.mapbox_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.mapbox_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.mapbox_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.mapbox_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.mapbox_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.mapbox_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.mapbox_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapData._make (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapData._replace (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapData._asdict (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.MapData.passed (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.MapData.progress (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.MapData.total (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__isShownAllQuestions (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getMapId (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__clearSavedAnswers (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getSurveyData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__processLinkedAnswers (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager._MapboxSurveyManager__findQuestionToShow (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getNextQuestion (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getPreviousQuestion (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getCurrentQuestionIdx (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getQuestion (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.resetSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getSelectedAnswers (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.saveAnswers (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getSurveyGroup (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.canContinue (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.startSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.getTotalQuestionsCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSurveyManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSurveyManager.clearSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.game_control.mapbox_controller - **IMPORTS** -> gui.mapbox.mapbox_helpers (Runtime module namespace reference)
- gui.game_control.mapbox_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.mapbox_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.mapbox_controller.ProgressionData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.mapbox_controller.ProgressionData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.ProgressionData.rewards (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ProgressionData._make (Runtime class dictionary)
- gui.game_control.mapbox_controller.ProgressionData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.ProgressionData.totalBattles (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.ProgressionData.minRank (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ProgressionData._asdict (Runtime class dictionary)
- gui.game_control.mapbox_controller.ProgressionData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.ProgressionData.surveys (Runtime property descriptor)
- gui.game_control.mapbox_controller.ProgressionData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.ProgressionData._replace (Runtime class dictionary)
- gui.game_control.mapbox_controller.ProgressionData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.ProgressionData.nextSubstage (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapboxProgressionCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxProgressionCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionCtx.getRequestType (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionCtx.isClanSyncRequired (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxProgressionCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxProgressionCtx.isCaching (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.mapbox_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.mapbox_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.mapbox_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.mapbox_controller.Configs - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.mapbox_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.mapbox_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.mapbox_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.mapbox_controller.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.getRequestType (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.getSurveyData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isClanSyncRequired (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxCompleteSurveyCtx.isCaching (Runtime class dictionary)
- gui.game_control.mapbox_controller.SELECTOR_BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.mapbox_controller.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.game_control.mapbox_controller.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSettingsManager.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSettingsManager.clearSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSettingsManager.stop (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSettingsManager.storeCycle (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSettingsManager.isMapVisited (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSettingsManager.start (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSettingsManager.addVisitedMap (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxSettingsManager - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxSettingsManager.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.mapbox_controller - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.game_control.mapbox_controller.RewardData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.mapbox_controller.RewardData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.RewardData.status (Runtime property descriptor)
- gui.game_control.mapbox_controller.RewardData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.RewardData._make (Runtime class dictionary)
- gui.game_control.mapbox_controller.RewardData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.RewardData._replace (Runtime class dictionary)
- gui.game_control.mapbox_controller.RewardData - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.RewardData._asdict (Runtime class dictionary)
- gui.game_control.mapbox_controller.RewardData - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.RewardData.bonusList (Runtime property descriptor)
- gui.game_control.mapbox_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.mapbox_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.mapbox_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.mapbox_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.mapbox_controller.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.game_control.mapbox_controller.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.mapbox_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.mapbox_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.mapbox_controller.TimerNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.mapbox_controller.TimerNotifier - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxController - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxController - **INHERITS** -> skeletons.gui.game_control.IMapboxController (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.isMapboxMode (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.fini (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__doSelectRandomPrb (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__updateMode (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.addVisitedMap (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.storeCycle (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.getAlertBlock (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__onUnitJoined (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.isMapVisited (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.init (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.getModeSettings (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.removeProgressionListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__timerUpdate (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__updateSavedTab (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.onDisconnected (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__eventAvailabilityUpdate (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.getProgressionData (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.onLobbyInited (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.isActive (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.showSurvey (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__selectRandomBattle (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_PROPERTY** -> gui.game_control.mapbox_controller.MapboxController.surveyManager (Runtime property descriptor)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__modeEntered (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__stopSubsystems (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.addProgressionListener (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.isAvailable (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController._MapboxController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.mapbox_controller.MapboxController - **DECLARES_METHOD** -> gui.game_control.mapbox_controller.MapboxController.isEnabled (Runtime class dictionary)
- gui.game_control.mapbox_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.mapbox_controller - **IMPORTS** -> gui.server_events.caches (Runtime module namespace reference)