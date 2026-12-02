# gui.game_control.referral_program_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.referral_program_controller
- **Objects:** 218
- **Updated:** 2026-12-02 11:05:28

## Objects

### gui.game_control.referral_program_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/referral_program_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "Configs", 
    "CustomActionsKeeper", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameWindowController", 
    "IAppLoader", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IReferralProgramController", 
    "ISettingsCore", 
    "LUI_RULES", 
    "POP_UP_CRITERIA", 
    "REFERRAL_COUNTER", 
    "ReferralProgramController", 
    "SFViewLoadParams", 
    "SUBVIEW_SOUND_SPACE", 
    "UI_STORAGE_KEYS", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "createReferralWebHandlers", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "getReferralProgramURL", 
    "isCurrentUserRecruit", 
    "logging", 
    "showHangar"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.AccountSettings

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

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.referral_program_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.referral_program_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.referral_program_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.referral_program_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.game_control.referral_program_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.referral_program_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.referral_program_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.Configs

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

### gui.game_control.referral_program_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.CustomActionsKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CustomActionsKeeper__actions", 
    "getAction", 
    "invoke", 
    "registerAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.CustomActionsKeeper.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.CustomActionsKeeper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.CustomActionsKeeper.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actor, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.CustomActionsKeeper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.CustomActionsKeeper.registerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actionId, actionHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.CustomActionsKeeper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.EVENT_BUS_SCOPE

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

### gui.game_control.referral_program_controller.Event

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

### gui.game_control.referral_program_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.referral_program_controller.GameWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_addListeners", 
    "_onSyncCompleted", 
    "_openWindow", 
    "_removeListeners", 
    "_showWindow", 
    "eventsCache", 
    "fini", 
    "getUrl", 
    "hideWindow", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameWindowController"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.referral_program_controller.GameWindowController._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController._openWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.referral_program_controller.GameWindowController._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController.getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController.hideWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.GameWindowController.showWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.GameWindowController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.game_control.referral_program_controller.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController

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

### gui.game_control.referral_program_controller.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILobbyContext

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

### gui.game_control.referral_program_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.referral_program_controller.IReferralProgramController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IReferralProgramController.getBubbleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IReferralProgramController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IReferralProgramController.isFirstIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IReferralProgramController.isNewReferralSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IReferralProgramController.setReferralHardDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDisabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.IReferralProgramController.updateBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ISettingsCore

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

### gui.game_control.referral_program_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.referral_program_controller.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.REFERRAL_COUNTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

referralButtonCounter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_ReferralProgramController__appLoader", 
    "_ReferralProgramController__checkReferralState", 
    "_ReferralProgramController__getBrowserView", 
    "_ReferralProgramController__limitedUIController", 
    "_ReferralProgramController__lobbyContext", 
    "_ReferralProgramController__onReferralConfigChanged", 
    "_ReferralProgramController__onReferralProgramButtonClicked", 
    "_ReferralProgramController__onServerSettingsChanged", 
    "_ReferralProgramController__processButtonPress", 
    "_ReferralProgramController__resetBubbleCount", 
    "_ReferralProgramController__setButtonCirclesShown", 
    "_ReferralProgramController__setViewedSeason", 
    "_ReferralProgramController__settingsCore", 
    "_ReferralProgramController__updateBubbleEvent", 
    "_ReferralProgramController__updateBubbleVisibility", 
    "_ReferralProgramController__updateReferralState", 
    "_addListeners", 
    "_getUrl", 
    "_openWindow", 
    "_removeListeners", 
    "getBubbleCount", 
    "hideWindow", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "setReferralHardDisabled", 
    "showWindow", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_window_controller.GameWindowController", 
    "skeletons.gui.game_control.IReferralProgramController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__checkReferralState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__getBrowserView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onReferralConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onReferralProgramButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__processButtonPress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__resetBubbleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__setButtonCirclesShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__setViewedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateBubbleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateBubbleVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateReferralState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController._openWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.ReferralProgramController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController.getBubbleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController.hideWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.ReferralProgramController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController.isFirstIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController.isNewReferralSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController.setReferralHardDisabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.ReferralProgramController.showWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.ReferralProgramController.updateBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.referral_program_controller.ReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.referral_program_controller.SFViewLoadParams"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller.SUBVIEW_SOUND_SPACE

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
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### gui.game_control.referral_program_controller.UI_STORAGE_KEYS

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.VIEW_ALIAS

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

### gui.game_control.referral_program_controller.WindowLayer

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.referral_program_controller._logger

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

### gui.game_control.referral_program_controller.createReferralWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.referral_program_controller.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.getReferralProgramURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.isCurrentUserRecruit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.referral_program_controller.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.game_control.referral_program_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.referral_program_controller.CustomActionsKeeper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.CustomActionsKeeper - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.CustomActionsKeeper.getAction (Runtime class dictionary)
- gui.game_control.referral_program_controller.CustomActionsKeeper - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.CustomActionsKeeper.invoke (Runtime class dictionary)
- gui.game_control.referral_program_controller.CustomActionsKeeper - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.CustomActionsKeeper.registerAction (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ILimitedUIController.isInited (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ILimitedUIController.version (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.game_control.referral_program_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.game_control.referral_program_controller.UI_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.referral_program_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.referral_program_controller.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.changeSpace (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.createBattle (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.attachCursor (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.fini (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.createLobby (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.detachCursor (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.showLobby (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.syncCursor (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.init (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.getApp (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.handleKey (Runtime class dictionary)
- gui.game_control.referral_program_controller.IAppLoader - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.game_control.referral_program_controller.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.referral_program_controller - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.game_control.referral_program_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.referral_program_controller.IReferralProgramController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.referral_program_controller.IReferralProgramController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.game_control.referral_program_controller.IReferralProgramController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.IReferralProgramController.isEnabled (Runtime property descriptor)
- gui.game_control.referral_program_controller.IReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.IReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IReferralProgramController.updateBubble (Runtime class dictionary)
- gui.game_control.referral_program_controller.IReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.game_control.referral_program_controller.IReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.game_control.referral_program_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.referral_program_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.referral_program_controller.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.referral_program_controller.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.referral_program_controller.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.GameWindowController - **INHERITS** -> skeletons.gui.game_control.IGameWindowController (Runtime class __bases__)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController.getUrl (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController._showWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController._onSyncCompleted (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController._removeListeners (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController.fini (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController._addListeners (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController.onDisconnected (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController.showWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController.onLobbyInited (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController._openWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.referral_program_controller.GameWindowController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.GameWindowController.hideWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.referral_program_controller.ReferralProgramController - **INHERITS** -> skeletons.gui.game_window_controller.GameWindowController (Runtime class __bases__)
- gui.game_control.referral_program_controller.ReferralProgramController - **INHERITS** -> skeletons.gui.game_control.IReferralProgramController (Runtime class __bases__)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._openWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__setViewedSeason (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onReferralProgramButtonClicked (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._removeListeners (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._getUrl (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateBubbleEvent (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ReferralProgramController.isEnabled (Runtime property descriptor)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateBubbleVisibility (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_PROPERTY** -> gui.game_control.referral_program_controller.ReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._addListeners (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController.onDisconnected (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__updateReferralState (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__checkReferralState (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController.updateBubble (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__onReferralConfigChanged (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__setButtonCirclesShown (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__processButtonPress (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__resetBubbleCount (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController.showWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController._ReferralProgramController__getBrowserView (Runtime class dictionary)
- gui.game_control.referral_program_controller.ReferralProgramController - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.ReferralProgramController.hideWindow (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.referral_program_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.referral_program_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.referral_program_controller.Configs - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.referral_program_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.referral_program_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.referral_program_controller.Event - **DECLARES_METHOD** -> gui.game_control.referral_program_controller.Event.clear (Runtime class dictionary)