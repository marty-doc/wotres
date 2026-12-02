# GrinchPersonality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchPersonality
- **Objects:** 149
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchPersonality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchPersonality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AIH_COMMANDS_DESC_MAP", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_CAP_COMPONENTS", 
    "ARENA_GUI_TYPE", 
    "AbilityBinderCommand", 
    "AccountSettings", 
    "AchievementFormatter", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "ClientGrinchBattleMode", 
    "FUNCTIONAL_FLAG", 
    "GRINCH_HANGAR_ALIASES", 
    "GameSeasonType", 
    "GrinchBattleMode", 
    "GrinchClientArenaComponents", 
    "GrinchCongratulationsMessageFormatter", 
    "GrinchHitDirectionController", 
    "GrinchHitDirectionControllerPlayer", 
    "GrinchProgressionRewardsSyncFormatter", 
    "GrinchPunishWindowHandler", 
    "GrinchRewardsHandler", 
    "GrinchVisualStateGOStorage", 
    "IPerformanceAnalyzer", 
    "KEY_SETTINGS", 
    "PREBATTLE_ACTION_NAME", 
    "PerformanceAnalyzer", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "addAttackReasonTypesFromExtension", 
    "addDamageInfoCodes", 
    "extendAccountSettings", 
    "fini", 
    "g_overrideScaleFormViewsConfig", 
    "grinch_constants", 
    "grinch_gui_constants", 
    "init", 
    "initCommonTypes", 
    "initGuiTypes", 
    "initScaleformGuiTypes", 
    "initSquadCommonTypes", 
    "preInit", 
    "registerAwardControllerHandler", 
    "registerGrinchHangarPresets", 
    "registerGrinchQuestsSorting", 
    "registerGrinchUnitRestrictionMessages", 
    "registerHitDirectionController", 
    "registerIgnoredModeForAutoSelectVehicle", 
    "start"
  ]
}

### GrinchPersonality.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### GrinchPersonality.ARENA_BONUS_TYPE_CAPS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### GrinchPersonality.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### GrinchPersonality.AbilityBinderCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### GrinchPersonality.AbilityBinderCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AbilityBinderCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input

### GrinchPersonality.AccountSettings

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

### GrinchPersonality.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### GrinchPersonality.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchPersonality.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchPersonality.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### GrinchPersonality.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, XML and Game Configuration

### GrinchPersonality.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchPersonality.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### GrinchPersonality.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### GrinchPersonality.AchievementFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HIDDEN_ACHIEVES", 
    "_HIDDEN_BADGE_IDS", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Progression and Economy

### GrinchPersonality.AchievementFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AchievementFormatter"
}

**Additional Topics:** Progression and Economy

### GrinchPersonality.AchievementFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AchievementFormatter"
}

**Additional Topics:** Progression and Economy

### GrinchPersonality.AchievementFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AchievementFormatter"
}

**Additional Topics:** Client-Server Communication, Progression and Economy

### GrinchPersonality.AchievementFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.AchievementFormatter"
}

**Additional Topics:** Events and Handlers, Progression and Economy

### GrinchPersonality.CTRL_MODE_NAME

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

### GrinchPersonality.CTRL_TYPE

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

### GrinchPersonality.ClientGrinchBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_GAME_SEASON_TYPE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_CLIENT_PRB_ACTION_NAME_SQUAD", 
    "_client_LobbyContextMenuOptions", 
    "_client_arenaDescrClass", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleControllersRepository", 
    "_client_battleEntry", 
    "_client_battleResultStatsCtrlClass", 
    "_client_controlModes", 
    "_client_gameControllers", 
    "_client_hangarEventBannerType", 
    "_client_lobbyRequiredLibraries", 
    "_client_lowPriorityWulfWindows", 
    "_client_messengerClientFormatters", 
    "_client_messengerServerFormatters", 
    "_client_modeSelectorItemsClass", 
    "_client_notificationActionHandlers", 
    "_client_platoonLayouts", 
    "_client_platoonViewClass", 
    "_client_platoonWelcomeViewClass", 
    "_client_prbEntityClass", 
    "_client_prbEntryPointClass", 
    "_client_prbSquadEntityClass", 
    "_client_prbSquadEntryPointClass", 
    "_client_providerBattleQueue", 
    "_client_seasonControllerHandler", 
    "_client_selectorColumn", 
    "_client_selectorItemsCreator", 
    "_client_selectorSquadItemsCreator", 
    "_client_sharedControllersRepository", 
    "_client_squadFinderClass"
  ], 
  "bases": [
    "grinch_common.grinch_battle_mode.GrinchBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_LobbyContextMenuOptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Localization and Text

### GrinchPersonality.ClientGrinchBattleMode._client_arenaDescrClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_battleControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### GrinchPersonality.ClientGrinchBattleMode._client_battleEntry

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_battleResultStatsCtrlClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_gameControllers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### GrinchPersonality.ClientGrinchBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### GrinchPersonality.ClientGrinchBattleMode._client_lobbyRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_lowPriorityWulfWindows

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### GrinchPersonality.ClientGrinchBattleMode._client_messengerClientFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### GrinchPersonality.ClientGrinchBattleMode._client_messengerServerFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Battle Logic, Social Features and Communication

### GrinchPersonality.ClientGrinchBattleMode._client_modeSelectorItemsClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_notificationActionHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### GrinchPersonality.ClientGrinchBattleMode._client_platoonLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_platoonViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### GrinchPersonality.ClientGrinchBattleMode._client_platoonWelcomeViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### GrinchPersonality.ClientGrinchBattleMode._client_prbEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### GrinchPersonality.ClientGrinchBattleMode._client_prbEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_prbSquadEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### GrinchPersonality.ClientGrinchBattleMode._client_prbSquadEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_providerBattleQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Matchmaker and Matchmaking

### GrinchPersonality.ClientGrinchBattleMode._client_seasonControllerHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### GrinchPersonality.ClientGrinchBattleMode._client_selectorColumn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_selectorItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_selectorSquadItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.ClientGrinchBattleMode._client_sharedControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### GrinchPersonality.ClientGrinchBattleMode._client_squadFinderClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.ClientGrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### GrinchPersonality.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### GrinchPersonality.GRINCH_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### GrinchPersonality.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

### GrinchPersonality.GrinchBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_BATTLE_RESULTS_CONFIG", 
    "_FAIRPLAY_VEHICLE_BATTLE_STATS_COMPONENT", 
    "_FORBIDDEN_VEHICLE_TAGS", 
    "_INVITATION_TYPE", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_REQUIRED_VEHICLE_TAGS", 
    "_ROSTER_TYPE", 
    "_SEASON_MANAGER_TYPE", 
    "_SEASON_TYPE", 
    "_SEASON_TYPE_BY_NAME", 
    "_SM_TYPES", 
    "_SM_TYPE_BATTLE_RESULT", 
    "_UNIT_MGR_FLAGS", 
    "_rosterClass"
  ], 
  "bases": [
    "constants_utils.AbstractBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### GrinchPersonality.GrinchBattleMode._rosterClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.GrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Matchmaker and Matchmaking

### GrinchPersonality.GrinchClientArenaComponents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_VISUAL_STATE_GO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### GrinchPersonality.GrinchCongratulationsMessageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchCongratulationsMessageFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### GrinchPersonality.GrinchCongratulationsMessageFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.GrinchCongratulationsMessageFormatter"
}

### GrinchPersonality.GrinchHitDirectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DAMAGE_PULL_CLASS"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components

### GrinchPersonality.GrinchHitDirectionController._DAMAGE_PULL_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.GrinchHitDirectionController"
}

**Additional Topics:** Damage and Destruction, Entities and Components

### GrinchPersonality.GrinchHitDirectionControllerPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components

### GrinchPersonality.GrinchProgressionRewardsSyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter", 
    "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Client-Server Communication

### GrinchPersonality.GrinchProgressionRewardsSyncFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.GrinchProgressionRewardsSyncFormatter"
}

**Additional Topics:** Progression and Economy, Client-Server Communication

### GrinchPersonality.GrinchPunishWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.PunishWindowHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### GrinchPersonality.GrinchPunishWindowHandler.channelType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchPersonality.GrinchPunishWindowHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### GrinchPersonality.GrinchRewardsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CLIENT_MSG_TYPE", 
    "_GrinchRewardsHandler__systemMessages", 
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy

### GrinchPersonality.GrinchRewardsHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.GrinchRewardsHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy

### GrinchPersonality.GrinchRewardsHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.GrinchRewardsHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy

### GrinchPersonality.GrinchVisualStateGOStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "retrieveGO", 
    "storeGO"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### GrinchPersonality.GrinchVisualStateGOStorage.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.GrinchVisualStateGOStorage"
}

**Additional Topics:** Damage and Destruction

### GrinchPersonality.GrinchVisualStateGOStorage.retrieveGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGameObjectId, componentName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.GrinchVisualStateGOStorage"
}

### GrinchPersonality.GrinchVisualStateGOStorage.storeGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGameObjectId, componentName, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.GrinchVisualStateGOStorage"
}

**Additional Topics:** Store and Purchases

### GrinchPersonality.IPerformanceAnalyzer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Statistics and Analytics

### GrinchPersonality.IPerformanceAnalyzer.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.IPerformanceAnalyzer"
}

**Additional Topics:** Statistics and Analytics

### GrinchPersonality.KEY_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### GrinchPersonality.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic

### GrinchPersonality.PerformanceAnalyzer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PerformanceAnalyzer__analyzeClientSystem", 
    "_PerformanceAnalyzer__settingsCore", 
    "getPerformanceGroup"
  ], 
  "bases": [
    "grinch.skeletons.performance_analyzer.IPerformanceAnalyzer"
  ]
}

**Additional Topics:** Statistics and Analytics

### GrinchPersonality.PerformanceAnalyzer._PerformanceAnalyzer__analyzeClientSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupLimitMap, defaultGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.PerformanceAnalyzer"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Platform and System Integration

### GrinchPersonality.PerformanceAnalyzer.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.PerformanceAnalyzer"
}

**Additional Topics:** Statistics and Analytics

### GrinchPersonality.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### GrinchPersonality.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchPersonality.VIEW_ALIAS"
}

**Additional Topics:** User Interface

### GrinchPersonality.addAttackReasonTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GrinchPersonality.addDamageInfoCodes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (infoCodesPerAttackReason, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction

### GrinchPersonality.extendAccountSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchPersonality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GrinchPersonality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GrinchPersonality.initCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GrinchPersonality.initGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GrinchPersonality.initScaleformGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### GrinchPersonality.initSquadCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GrinchPersonality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GrinchPersonality.registerAwardControllerHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Events and Handlers

### GrinchPersonality.registerGrinchHangarPresets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### GrinchPersonality.registerGrinchQuestsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### GrinchPersonality.registerGrinchUnitRestrictionMessages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### GrinchPersonality.registerHitDirectionController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, hitDirectionType, hitDirectionPlayerType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Entities and Components

### GrinchPersonality.registerIgnoredModeForAutoSelectVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeFlags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### GrinchPersonality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- GrinchPersonality.GrinchPunishWindowHandler - **INHERITS** -> gui.game_control.AwardController.PunishWindowHandler (Runtime class __bases__)
- GrinchPersonality.GrinchPunishWindowHandler - **DECLARES_PROPERTY** -> GrinchPersonality.GrinchPunishWindowHandler.channelType (Runtime property descriptor)
- GrinchPersonality.GRINCH_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchPersonality.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchPersonality.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- GrinchPersonality.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.GrinchClientArenaComponents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchPersonality.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- GrinchPersonality.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> GrinchPersonality.ARENA_BONUS_TYPE_CAPS._const_type (Runtime class dictionary)
- GrinchPersonality.PerformanceAnalyzer - **INHERITS** -> grinch.skeletons.performance_analyzer.IPerformanceAnalyzer (Runtime class __bases__)
- GrinchPersonality.PerformanceAnalyzer - **DECLARES_METHOD** -> GrinchPersonality.PerformanceAnalyzer._PerformanceAnalyzer__analyzeClientSystem (Runtime class dictionary)
- GrinchPersonality.PerformanceAnalyzer - **DECLARES_METHOD** -> GrinchPersonality.PerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- GrinchPersonality - **IMPORTS** -> grinch_common.grinch_constants (Runtime module namespace reference)
- GrinchPersonality.IPerformanceAnalyzer - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- GrinchPersonality.IPerformanceAnalyzer - **DECLARES_METHOD** -> GrinchPersonality.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- GrinchPersonality.GrinchBattleMode - **INHERITS** -> constants_utils.AbstractBattleMode (Runtime class __bases__)
- GrinchPersonality.GrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.GrinchBattleMode._rosterClass (Runtime property descriptor)
- GrinchPersonality.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setManualData (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._getValue (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setCounters (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.clearCache (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getCounters (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._readSection (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getFilter (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.convert (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setFilter (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getManualData (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings._setValue (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.onSettingsChanging (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchPersonality.AccountSettings.setSessionSettings (Runtime class dictionary)
- GrinchPersonality.AchievementFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- GrinchPersonality.AchievementFormatter - **DECLARES_METHOD** -> GrinchPersonality.AchievementFormatter.isAsync (Runtime class dictionary)
- GrinchPersonality.AchievementFormatter - **DECLARES_METHOD** -> GrinchPersonality.AchievementFormatter.isNotify (Runtime class dictionary)
- GrinchPersonality.AchievementFormatter - **DECLARES_METHOD** -> GrinchPersonality.AchievementFormatter.format (Runtime class dictionary)
- GrinchPersonality.AchievementFormatter - **DECLARES_METHOD** -> GrinchPersonality.AchievementFormatter.canBeEmpty (Runtime class dictionary)
- GrinchPersonality.GrinchVisualStateGOStorage - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- GrinchPersonality.GrinchVisualStateGOStorage - **DECLARES_METHOD** -> GrinchPersonality.GrinchVisualStateGOStorage.destroy (Runtime class dictionary)
- GrinchPersonality.GrinchVisualStateGOStorage - **DECLARES_METHOD** -> GrinchPersonality.GrinchVisualStateGOStorage.storeGO (Runtime class dictionary)
- GrinchPersonality.GrinchVisualStateGOStorage - **DECLARES_METHOD** -> GrinchPersonality.GrinchVisualStateGOStorage.retrieveGO (Runtime class dictionary)
- GrinchPersonality.CTRL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchPersonality.ClientGrinchBattleMode - **INHERITS** -> grinch_common.grinch_battle_mode.GrinchBattleMode (Runtime class __bases__)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_platoonLayouts (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_squadFinderClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_selectorColumn (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_providerBattleQueue (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_controlModes (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_battleEntry (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_arenaDescrClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_gameControllers (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_battleControllersRepository (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_prbEntityClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_platoonViewClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- GrinchPersonality.ClientGrinchBattleMode - **DECLARES_PROPERTY** -> GrinchPersonality.ClientGrinchBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- GrinchPersonality.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- GrinchPersonality.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.VIEW_ALIAS - **DECLARES_METHOD** -> GrinchPersonality.VIEW_ALIAS._const_type (Runtime class dictionary)
- GrinchPersonality.GrinchHitDirectionControllerPlayer - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer (Runtime class __bases__)
- GrinchPersonality.AbilityBinderCommand - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- GrinchPersonality.AbilityBinderCommand - **DECLARES_METHOD** -> GrinchPersonality.AbilityBinderCommand.handleKeyEvent (Runtime class dictionary)
- GrinchPersonality - **IMPORTS** -> grinch.gui.grinch_gui_constants (Runtime module namespace reference)
- GrinchPersonality.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- GrinchPersonality.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.GrinchRewardsHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- GrinchPersonality.GrinchRewardsHandler - **DECLARES_METHOD** -> GrinchPersonality.GrinchRewardsHandler._showAward (Runtime class dictionary)
- GrinchPersonality.GrinchRewardsHandler - **DECLARES_METHOD** -> GrinchPersonality.GrinchRewardsHandler._needToShowAward (Runtime class dictionary)
- GrinchPersonality.GrinchProgressionRewardsSyncFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- GrinchPersonality.GrinchProgressionRewardsSyncFormatter - **INHERITS** -> grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter (Runtime class __bases__)
- GrinchPersonality.GrinchProgressionRewardsSyncFormatter - **DECLARES_METHOD** -> GrinchPersonality.GrinchProgressionRewardsSyncFormatter.format (Runtime class dictionary)
- GrinchPersonality.GrinchHitDirectionController - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- GrinchPersonality.GrinchHitDirectionController - **DECLARES_METHOD** -> GrinchPersonality.GrinchHitDirectionController._DAMAGE_PULL_CLASS (Runtime class dictionary)
- GrinchPersonality.GrinchCongratulationsMessageFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- GrinchPersonality.GrinchCongratulationsMessageFormatter - **DECLARES_METHOD** -> GrinchPersonality.GrinchCongratulationsMessageFormatter.format (Runtime class dictionary)
- GrinchPersonality.GameSeasonType - **INHERITS** -> constants.GameSeasonType (Runtime class __bases__)
- GrinchPersonality.GameSeasonType - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- GrinchPersonality.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- GrinchPersonality.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> GrinchPersonality.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)