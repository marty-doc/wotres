# last_stand_personality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand_personality
- **Objects:** 150
- **Updated:** 2026-12-02 11:21:41

## Objects

### last_stand_personality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand_personality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "BATTLE_CHANNEL", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "ClientLastStandBattleMode", 
    "ClientLastStandHardBattleMode", 
    "ClientLastStandMediumBattleMode", 
    "HAS_DEV_RESOURCES", 
    "ILSQuestsUICache", 
    "KEY_SETTINGS", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LOG_DEBUG", 
    "LSArcadeControlMode", 
    "LSQuestsUICache", 
    "LSSniperControlMode", 
    "LS_BATTLE_CHAT_COMMAND_SETTINGS", 
    "_SM_TYPE", 
    "absolute_import", 
    "addAttackReasonTypesFromExtension", 
    "addBattleChatCommands", 
    "addBattleEventTypesFromExtension", 
    "addDamageInfoCodes", 
    "addDamageResistanceReasonsFromExtension", 
    "checkAbilities", 
    "fini", 
    "g_overrideScaleFormViewsConfig", 
    "init", 
    "initAdditionalGuiTypes", 
    "initBattleCtrlIDs", 
    "initCommonTypes", 
    "initGuiTypes", 
    "initScaleformGuiTypes", 
    "initSquadAssemblerCommonTypes", 
    "initSquadCommonTypes", 
    "last_stand_constants", 
    "ls_battle_constants", 
    "ls_gui_constants", 
    "preInit", 
    "registerAdditionalParams", 
    "registerScaleformBattlePackages", 
    "start"
  ]
}

### last_stand_personality.AccountSettings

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand_personality.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand_personality.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand_personality.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand_personality.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, XML and Game Configuration

### last_stand_personality.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand_personality.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### last_stand_personality.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### last_stand_personality.BATTLE_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### last_stand_personality.BATTLE_CHANNEL._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_ITEM(initFlag, name, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic

### last_stand_personality.BATTLE_CHANNEL.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic

### last_stand_personality.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### last_stand_personality.CTRL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_personality.ClientLastStandBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_CLIENT_PRB_ACTION_NAME_SQUAD", 
    "_client_DynamicObjectCacheClass", 
    "_client_LobbyContextMenuOptions", 
    "_client_advancedChatComponent", 
    "_client_arenaDescrClass", 
    "_client_awardControllerHandlers", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleChannelController", 
    "_client_battleControllersRepository", 
    "_client_battleEntry", 
    "_client_battleResultStatsCtrlClass", 
    "_client_battleResultsReusables", 
    "_client_bonusTokens", 
    "_client_canSelectPrbEntity", 
    "_client_controlModes", 
    "_client_customizationHangarDisabled", 
    "_client_equipmentItems", 
    "_client_equipmentItemsTooltipMovies", 
    "_client_equipmentTriggers", 
    "_client_gameControllers", 
    "_client_guiItemsCacheInvalidators", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarEventBannerType", 
    "_client_hangarPresetsReader", 
    "_client_lobbyRequiredLibraries", 
    "_client_lowPriorityWulfWindows", 
    "_client_messengerServerFormatters", 
    "_client_modeSelectorItemsClass", 
    "_client_platoonLayouts", 
    "_client_platoonSearchViewClass", 
    "_client_platoonViewClass", 
    "_client_platoonWelcomeViewClass", 
    "_client_prbEntityClass", 
    "_client_prbEntryPointClass", 
    "_client_prbSquadEntityClass", 
    "_client_prbSquadEntryPointClass", 
    "_client_readyVehicleCheckers", 
    "_client_selectorColumn", 
    "_client_selectorItemsCreator", 
    "_client_selectorSquadItemsCreator", 
    "_client_sharedControllersRepository", 
    "_client_squadFinderClass", 
    "_client_tokenQuestsSubFormatters", 
    "_client_unitMembersOrderKey", 
    "_client_viewsForMonitoring"
  ], 
  "bases": [
    "last_stand_common.last_stand_constants.LastStandBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_DynamicObjectCacheClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_LobbyContextMenuOptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Localization and Text

### last_stand_personality.ClientLastStandBattleMode._client_advancedChatComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_arenaDescrClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_awardControllerHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_battleChannelController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_battleControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_battleEntry

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_battleResultStatsCtrlClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_battleResultsReusables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_bonusTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_canSelectPrbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_customizationHangarDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Battle Logic, Client-Server Communication, Vehicle Customization

### last_stand_personality.ClientLastStandBattleMode._client_equipmentItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_equipmentItemsTooltipMovies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_equipmentTriggers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_gameControllers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_guiItemsCacheInvalidators

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_hangarDynamicGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_personality.ClientLastStandBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### last_stand_personality.ClientLastStandBattleMode._client_hangarPresetsReader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_personality.ClientLastStandBattleMode._client_lobbyRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_lowPriorityWulfWindows

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_personality.ClientLastStandBattleMode._client_messengerServerFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Battle Logic, Social Features and Communication

### last_stand_personality.ClientLastStandBattleMode._client_modeSelectorItemsClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_platoonLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_platoonSearchViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_personality.ClientLastStandBattleMode._client_platoonViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_personality.ClientLastStandBattleMode._client_platoonWelcomeViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_personality.ClientLastStandBattleMode._client_prbEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_prbEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_prbSquadEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_prbSquadEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_readyVehicleCheckers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### last_stand_personality.ClientLastStandBattleMode._client_selectorColumn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_selectorItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_selectorSquadItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_sharedControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_personality.ClientLastStandBattleMode._client_squadFinderClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_tokenQuestsSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### last_stand_personality.ClientLastStandBattleMode._client_unitMembersOrderKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandBattleMode._client_viewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_personality.ClientLastStandHardBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_QUEUE_TYPE", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarPresetsReader"
  ], 
  "bases": [
    "last_stand_personality.ClientLastStandBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandHardBattleMode._client_hangarDynamicGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandHardBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_personality.ClientLastStandHardBattleMode._client_hangarPresetsReader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandHardBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_personality.ClientLastStandMediumBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_QUEUE_TYPE", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarPresetsReader"
  ], 
  "bases": [
    "last_stand_personality.ClientLastStandBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_personality.ClientLastStandMediumBattleMode._client_hangarDynamicGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandMediumBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_personality.ClientLastStandMediumBattleMode._client_hangarPresetsReader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_personality.ClientLastStandMediumBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_personality.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration

### last_stand_personality.ILSQuestsUICache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Missions and Objectives

### last_stand_personality.ILSQuestsUICache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.ILSQuestsUICache"
}

**Additional Topics:** Missions and Objectives

### last_stand_personality.KEY_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_personality.LAST_STAND_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### last_stand_personality.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### last_stand_personality.LSArcadeControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.ArcadeControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### last_stand_personality.LSArcadeControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.LSArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Events and Handlers, Controls and Input

### last_stand_personality.LSQuestsUICache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_eventsCache", 
    "_onQuestsUpdated", 
    "_onSyncCompleted", 
    "_updateCache", 
    "fini", 
    "getQuests", 
    "onLobbyStarted"
  ], 
  "bases": [
    "last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache"
  ]
}

**Additional Topics:** Missions and Objectives

### last_stand_personality.LSQuestsUICache._onQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.LSQuestsUICache"
}

**Additional Topics:** Missions and Objectives

### last_stand_personality.LSQuestsUICache._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.LSQuestsUICache"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### last_stand_personality.LSQuestsUICache._updateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.LSQuestsUICache"
}

**Additional Topics:** Missions and Objectives

### last_stand_personality.LSQuestsUICache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.LSQuestsUICache"
}

**Additional Topics:** Missions and Objectives

### last_stand_personality.LSQuestsUICache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.LSQuestsUICache"
}

**Additional Topics:** Missions and Objectives

### last_stand_personality.LSQuestsUICache.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.LSQuestsUICache"
}

**Additional Topics:** Missions and Objectives

### last_stand_personality.LSSniperControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios

### last_stand_personality.LSSniperControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_personality.LSSniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Events and Handlers, Controls and Input

### last_stand_personality.addAttackReasonTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.addBattleChatCommands

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (commands)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand_personality.addBattleEventTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extBattleEventType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Events and Handlers

### last_stand_personality.addDamageInfoCodes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (infoCodesPerAttackReason, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction

### last_stand_personality.addDamageResistanceReasonsFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extDmgResistReasonType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction

### last_stand_personality.checkAbilities

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.initAdditionalGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.initBattleCtrlIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### last_stand_personality.initCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.initGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.initScaleformGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand_personality.initSquadAssemblerCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.initSquadCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.registerAdditionalParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_personality.registerScaleformBattlePackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, File System and Packages, User Interface, Resources and Configuration

### last_stand_personality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand_personality.BATTLE_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_personality.BATTLE_CHANNEL - **DECLARES_METHOD** -> last_stand_personality.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- last_stand_personality.BATTLE_CHANNEL - **DECLARES_METHOD** -> last_stand_personality.BATTLE_CHANNEL._ITEM (Runtime class dictionary)
- last_stand_personality.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_personality.CTRL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_personality - **IMPORTS** -> last_stand.gui.battle_control.ls_battle_constants (Runtime module namespace reference)
- last_stand_personality.ILSQuestsUICache - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand_personality.ILSQuestsUICache - **DECLARES_METHOD** -> last_stand_personality.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand_personality.ClientLastStandBattleMode - **INHERITS** -> last_stand_common.last_stand_constants.LastStandBattleMode (Runtime class __bases__)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_controlModes (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_platoonLayouts (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_squadFinderClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_selectorColumn (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_equipmentItems (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_battleEntry (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_equipmentTriggers (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_arenaDescrClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_gameControllers (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_battleControllersRepository (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_prbEntityClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_platoonViewClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_advancedChatComponent (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_battleResultsReusables (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_battleChannelController (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- last_stand_personality.ClientLastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandBattleMode._client_bonusTokens (Runtime property descriptor)
- last_stand_personality.LAST_STAND_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_personality - **IMPORTS** -> last_stand_common.last_stand_constants (Runtime module namespace reference)
- last_stand_personality.ClientLastStandHardBattleMode - **INHERITS** -> last_stand_personality.ClientLastStandBattleMode (Runtime class __bases__)
- last_stand_personality.ClientLastStandHardBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandHardBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- last_stand_personality.ClientLastStandHardBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandHardBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- last_stand_personality.LSSniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- last_stand_personality.LSSniperControlMode - **DECLARES_METHOD** -> last_stand_personality.LSSniperControlMode.handleKeyEvent (Runtime class dictionary)
- last_stand_personality - **IMPORTS** -> last_stand.gui.ls_gui_constants (Runtime module namespace reference)
- last_stand_personality.LSArcadeControlMode - **INHERITS** -> AvatarInputHandler.control_modes.ArcadeControlMode (Runtime class __bases__)
- last_stand_personality.LSArcadeControlMode - **DECLARES_METHOD** -> last_stand_personality.LSArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- last_stand_personality.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setManualData (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._getValue (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setCounters (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.clearCache (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getCounters (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._readSection (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getFilter (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.convert (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setFilter (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getManualData (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings._setValue (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.onSettingsChanging (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand_personality.AccountSettings - **DECLARES_METHOD** -> last_stand_personality.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand_personality.ClientLastStandMediumBattleMode - **INHERITS** -> last_stand_personality.ClientLastStandBattleMode (Runtime class __bases__)
- last_stand_personality.ClientLastStandMediumBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandMediumBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- last_stand_personality.ClientLastStandMediumBattleMode - **DECLARES_PROPERTY** -> last_stand_personality.ClientLastStandMediumBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- last_stand_personality.LSQuestsUICache - **INHERITS** -> last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache (Runtime class __bases__)
- last_stand_personality.LSQuestsUICache - **DECLARES_METHOD** -> last_stand_personality.LSQuestsUICache._onSyncCompleted (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache - **DECLARES_METHOD** -> last_stand_personality.LSQuestsUICache._onQuestsUpdated (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache - **DECLARES_METHOD** -> last_stand_personality.LSQuestsUICache.onLobbyStarted (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache - **DECLARES_METHOD** -> last_stand_personality.LSQuestsUICache.fini (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache - **DECLARES_METHOD** -> last_stand_personality.LSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand_personality.LSQuestsUICache - **DECLARES_METHOD** -> last_stand_personality.LSQuestsUICache._updateCache (Runtime class dictionary)