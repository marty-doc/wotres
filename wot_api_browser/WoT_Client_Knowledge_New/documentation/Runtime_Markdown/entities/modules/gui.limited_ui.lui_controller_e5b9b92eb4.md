# gui.limited_ui.lui_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.limited_ui.lui_controller
- **Objects:** 231
- **Updated:** 2026-12-02 11:14:23

## Objects

### gui.limited_ui.lui_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/limited_ui/lui_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "AccountSettings", 
    "CACHE_SYNC_REASON", 
    "CallHandlerReason", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventManager", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ISystemMessages", 
    "LimitedUIController", 
    "LuiRuleTypes", 
    "NotificationPriorityLevel", 
    "R", 
    "RulesStorageMaker", 
    "SCH_CLIENT_MSG_TYPE", 
    "_ACC_SETTINGS_SWITCHER_FLAG", 
    "_LimitedUIConditionsService", 
    "_SM_TYPE", 
    "_TUTORIAL_HINTS_CLASS_CONDITION", 
    "_logger", 
    "backport", 
    "defaultdict", 
    "dependency", 
    "enum", 
    "events", 
    "g_eventBus", 
    "getTokensInfo", 
    "isOutOfWallet", 
    "itervalues", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.AccountSettings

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

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.limited_ui.lui_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.limited_ui.lui_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.limited_ui.lui_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.limited_ui.lui_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.limited_ui.lui_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.limited_ui.lui_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.limited_ui.lui_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.CallHandlerReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMPLETE_CONDITION", 
    "COMPLETE_RULE", 
    "FEATURE_STATE_CHANGED", 
    "SETTINGS_CHANGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.CallHandlerReason._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.CallHandlerReason"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.Configs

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

### gui.limited_ui.lui_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.Event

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

### gui.limited_ui.lui_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.EventManager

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

### gui.limited_ui.lui_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.limited_ui.lui_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILobbyContext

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

### gui.limited_ui.lui_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.ISystemMessages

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

### gui.limited_ui.lui_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### gui.limited_ui.lui_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.limited_ui.lui_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.limited_ui.lui_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.limited_ui.lui_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.limited_ui.lui_controller.LimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "_LimitedUIController__buildRules", 
    "_LimitedUIController__changeSwitcherNotifier", 
    "_LimitedUIController__checkCondition", 
    "_LimitedUIController__checkNoviceRulesCompletion", 
    "_LimitedUIController__checkRule", 
    "_LimitedUIController__clear", 
    "_LimitedUIController__clearObservers", 
    "_LimitedUIController__completeRule", 
    "_LimitedUIController__completeRules", 
    "_LimitedUIController__initialize", 
    "_LimitedUIController__isNoviceRulesTurnedOff", 
    "_LimitedUIController__isRuleCompleted", 
    "_LimitedUIController__isRulesForNoviceCompleted", 
    "_LimitedUIController__itemsCache", 
    "_LimitedUIController__lobbyContext", 
    "_LimitedUIController__notifyObservers", 
    "_LimitedUIController__onConditionUpdated", 
    "_LimitedUIController__onItemsCacheSyncCompleted", 
    "_LimitedUIController__onServerSettingsChanged", 
    "_LimitedUIController__onServerSettingsSyncCompleted", 
    "_LimitedUIController__onUpdateLimitedUISettings", 
    "_LimitedUIController__restoreSkippedObservers", 
    "_LimitedUIController__sendSysMessage", 
    "_LimitedUIController__settingsCore", 
    "_LimitedUIController__storeSkippedObservers", 
    "_LimitedUIController__subscribe", 
    "_LimitedUIController__systemMessages", 
    "_LimitedUIController__tryNotifyStateChanged", 
    "_LimitedUIController__turnOffNoviceRules", 
    "_LimitedUIController__unsubscribe", 
    "_LimitedUIController__updateActiveRules", 
    "_LimitedUIController__updateConfig", 
    "_LimitedUIController__updateObservers", 
    "_LimitedUIController__updateStatus", 
    "_LimitedUIController__updateTutorialHints", 
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "fini", 
    "hasConfig", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.ILimitedUIController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__buildRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__changeSwitcherNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkNoviceRulesCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__clearObservers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (observers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__completeRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isNoviceRulesTurnedOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isRulesForNoviceCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__notifyObservers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onConditionUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateReason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onServerSettingsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onUpdateLimitedUISettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__restoreSkippedObservers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__sendSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__storeSkippedObservers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__tryNotifyStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__turnOffNoviceRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateActiveRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateObservers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateTutorialHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.LimitedUIController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.hasConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.LimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller.LimitedUIController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_controller.LimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.LuiRuleTypes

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.limited_ui.lui_controller.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.limited_ui.lui_controller.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.limited_ui.lui_controller.RulesStorageMaker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_RulesStorageMaker__makeRuleData", 
    "_RulesStorageMaker__makeRules", 
    "_RulesStorageMaker__makeRulesData", 
    "_RulesStorageMaker__normalizeRuleItem", 
    "makeStorage", 
    "updateStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRuleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idGen, expressionStr, message, ruleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rawRulesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRulesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleType, rules, idGen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__normalizeRuleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, rulesIDs, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.RulesStorageMaker.makeStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.RulesStorageMaker.updateStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, storage, rawRulesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.RulesStorageMaker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller._ACC_SETTINGS_SWITCHER_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

luiSwitcherState

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_controller._LimitedUIConditionsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LimitedUIConditionsService__onUpdated", 
    "_LimitedUIConditionsService__registerConditions", 
    "_LimitedUIConditionsService__unregisterConditions", 
    "destroy", 
    "fillContext", 
    "updateActiveTokens"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__onUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__registerConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, refConditionsInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__unregisterConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller._LimitedUIConditionsService.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller._LimitedUIConditionsService.fillContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.limited_ui.lui_controller._LimitedUIConditionsService.updateActiveTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller._LimitedUIConditionsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller._TUTORIAL_HINTS_CLASS_CONDITION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LimitedUIHintChecker

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller._logger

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

### gui.limited_ui.lui_controller.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_controller.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.getTokensInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.isOutOfWallet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.limited_ui.lui_controller.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.limited_ui.lui_controller.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.limited_ui.lui_controller.defaultdict - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.defaultdict.copy (Runtime class dictionary)
- gui.limited_ui.lui_controller - **IMPORTS** -> enum (Runtime module namespace reference)
- gui.limited_ui.lui_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ILimitedUIController.isInited (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ILimitedUIController.version (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.limited_ui.lui_controller.LuiRuleTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.limited_ui.lui_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.limited_ui.lui_controller.CallHandlerReason - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.limited_ui.lui_controller.CallHandlerReason - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.CallHandlerReason._member_type_ (Runtime class dictionary)
- gui.limited_ui.lui_controller.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.limited_ui.lui_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.update (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.limited_ui.lui_controller.ILobbyContext - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.limited_ui.lui_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.limited_ui.lui_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.limited_ui.lui_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.IItemsCache.items (Runtime property descriptor)
- gui.limited_ui.lui_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.limited_ui.lui_controller.IItemsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.IItemsCache.update (Runtime class dictionary)
- gui.limited_ui.lui_controller.IItemsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.IItemsCache.fini (Runtime class dictionary)
- gui.limited_ui.lui_controller.IItemsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.IItemsCache.init (Runtime class dictionary)
- gui.limited_ui.lui_controller.IItemsCache - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.init (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ISettingsCore.options (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.limited_ui.lui_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.limited_ui.lui_controller.RulesStorageMaker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__normalizeRuleItem (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.RulesStorageMaker.updateStorage (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRuleData (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.RulesStorageMaker.makeStorage (Runtime class dictionary)
- gui.limited_ui.lui_controller.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.RulesStorageMaker._RulesStorageMaker__makeRulesData (Runtime class dictionary)
- gui.limited_ui.lui_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.limited_ui.lui_controller._LimitedUIConditionsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller._LimitedUIConditionsService - **DECLARES_METHOD** -> gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__onUpdated (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService - **DECLARES_METHOD** -> gui.limited_ui.lui_controller._LimitedUIConditionsService.updateActiveTokens (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService - **DECLARES_METHOD** -> gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__unregisterConditions (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService - **DECLARES_METHOD** -> gui.limited_ui.lui_controller._LimitedUIConditionsService._LimitedUIConditionsService__registerConditions (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService - **DECLARES_METHOD** -> gui.limited_ui.lui_controller._LimitedUIConditionsService.fillContext (Runtime class dictionary)
- gui.limited_ui.lui_controller._LimitedUIConditionsService - **DECLARES_METHOD** -> gui.limited_ui.lui_controller._LimitedUIConditionsService.destroy (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.ISystemMessages - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISystemMessages.init (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISystemMessages - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.limited_ui.lui_controller.ISystemMessages - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISystemMessages - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.limited_ui.lui_controller.ISystemMessages - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.limited_ui.lui_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.EventManager - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.limited_ui.lui_controller.EventManager - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.EventManager.clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.EventManager - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.EventManager.register (Runtime class dictionary)
- gui.limited_ui.lui_controller.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.limited_ui.lui_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.limited_ui.lui_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.convert (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_controller.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.limited_ui.lui_controller.Configs - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.Configs._member_type_ (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **INHERITS** -> skeletons.gui.game_control.ILimitedUIController (Runtime class __bases__)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.LimitedUIController.isInited (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__clear (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__changeSwitcherNotifier (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateTutorialHints (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__clearObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onServerSettingsSyncCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.fini (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__initialize (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.onAccountBecomePlayer (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__completeRule (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__notifyObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateActiveRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.completeRule (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.LimitedUIController.hasConfig (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.LimitedUIController.isEnabled (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__restoreSkippedObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onConditionUpdated (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkNoviceRulesCompletion (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onServerSettingsChanged (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.LimitedUIController.version (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.stopObserve (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.LimitedUIController.configVersion (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.startObserve (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_PROPERTY** -> gui.limited_ui.lui_controller.LimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__turnOffNoviceRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onUpdateLimitedUISettings (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isNoviceRulesTurnedOff (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__buildRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateConfig (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.stopObserves (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__completeRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateStatus (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.onDisconnected (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__isRulesForNoviceCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__unsubscribe (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkCondition (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__storeSkippedObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__sendSysMessage (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.completeAllRules (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__tryNotifyStateChanged (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController.startObserves (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__updateObservers (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__subscribe (Runtime class dictionary)
- gui.limited_ui.lui_controller.LimitedUIController - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.LimitedUIController._LimitedUIController__checkRule (Runtime class dictionary)
- gui.limited_ui.lui_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.limited_ui.lui_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.limited_ui.lui_controller.Event - **DECLARES_METHOD** -> gui.limited_ui.lui_controller.Event.clear (Runtime class dictionary)