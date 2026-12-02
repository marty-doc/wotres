# battle_royale.gui.game_control.battle_royale_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/battle_royale.gui.game_control.battle_royale_controller
- **Objects:** 350
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.game_control.battle_royale_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 103, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "AmmoTypes", 
    "BATTLE_ROYALE_GAME_LIMIT_TYPE", 
    "BATTLE_ROYALE_GROUPS_ID", 
    "BATTLE_ROYALE_SCENE", 
    "BATTLE_ROYALE_STATS_ENABLED", 
    "BRVoiceOverController", 
    "BR_COIN", 
    "BattleReplay", 
    "BattleRoyaleConfig", 
    "BattleRoyaleController", 
    "BattleRoyaleModeState", 
    "BattleRoyalePerfProblems", 
    "BattleRoyaleProgressionPoints", 
    "BattleRoyaleSeason", 
    "BattleRoyaleSubMode", 
    "BigWorld", 
    "CURRENT_VEHICLE", 
    "Configs", 
    "DynamicMoney", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_NATIONS_ORDER_INDEX", 
    "GUI_SETTINGS", 
    "HARDWARE_SCORE_PARAMS", 
    "IBRProgressionOnTokensController", 
    "IBattleRoyaleController", 
    "IBattleRoyaleTournamentController", 
    "IBattleSessionProvider", 
    "IEventsCache", 
    "IEventsNotificationsController", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPrbListener", 
    "LeavePrbAction", 
    "Notifiable", 
    "PERFORMANCE_GROUP_LIMITS", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PROFILE_DROPDOWN_KEYS", 
    "PeriodType", 
    "PeriodicNotifier", 
    "PrbAction", 
    "ProfilePageEvent", 
    "ProfileStatisticEvent", 
    "ProfileTechniqueEvent", 
    "QUEUE_TYPE", 
    "R", 
    "REQ_CRITERIA", 
    "ROYALE_INTRO_VIDEO_SHOWN_FOR_SEASON", 
    "ROYALE_VEHICLE", 
    "SELECTOR_BATTLE_TYPES", 
    "SERVER_CMD_CHANGE_HANGAR", 
    "SERVER_CMD_CHANGE_HANGAR_PREM", 
    "STP_COIN", 
    "SUB_MODE_ID_KEY", 
    "SeasonProvider", 
    "SelectorBattleTypesUtils", 
    "ShellParams", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "VEHICLE_TAGS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "VIEW_ALIAS", 
    "_PERIOD_INFO_TO_MOD_STATE", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "first", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_prbLoader", 
    "getGraphicsEngineValue", 
    "getParentWindow", 
    "groupby", 
    "isBattleRoyale", 
    "json", 
    "logging", 
    "lzip", 
    "makeTupleByDict", 
    "namedtuple", 
    "nextTick", 
    "partial", 
    "season_common", 
    "showBrowserOverlayView", 
    "showInfoPage", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BATTLE_ROYALE_GAME_LIMIT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BATTLE_ROYALE_GROUPS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleroyale_group

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BRVoiceOverController__compactDescrToSwitchValue", 
    "_BRVoiceOverController__isRuRealm", 
    "_BRVoiceOverController__onVehicleEnterWorld", 
    "_BRVoiceOverController__switchRuValue", 
    "_BRVoiceOverController__updateBattleSwitches", 
    "activate", 
    "deactivate", 
    "fini", 
    "init", 
    "onAvatarBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__compactDescrToSwitchValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__isRuRealm

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__switchRuValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__updateBattleSwitches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BR_COIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

brcoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyalePerfProblems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleRoyaleProgressionPoints(lastInRange, points)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lastInRange", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleRoyaleProgressionPoints object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleRoyaleProgressionPoints object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints.lastInRange

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints.points

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildCycle"
  ], 
  "bases": [
    "season_common.GameSeason"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason._buildCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, status, start, end, number, announceOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "UNDEFINED", 
    "isCompound", 
    "isDynCompound", 
    "isSpecCompound", 
    "toMoneyTuple"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.DynamicMoney"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isDynCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.DynamicMoney"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isSpecCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.DynamicMoney"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.DynamicMoney"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getSelectedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.resetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.updateParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, participants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.battle_royale_controller.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.PREBATTLE_TYPE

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

### battle_royale.gui.game_control.battle_royale_controller.PROFILE_DROPDOWN_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ProfilePageEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "SELECT_PROFILE_ALIAS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ProfileStatisticEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DISPOSE", 
    "SELECT_BATTLE_TYPE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_controller.QUEUE_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.game_control.battle_royale_controller.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SELECTOR_BATTLE_TYPES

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

### battle_royale.gui.game_control.battle_royale_controller.STP_COIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stpcoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SUB_MODE_ID_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SubModeId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._SeasonProvider__getNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getAlertBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getAllPeripheryIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getHostList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._hasPrimeStatusServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ShellParams__getShellDescriptor", 
    "_ShellParams__getShellType", 
    "_ShellParams__isModernHE", 
    "_extractRawParams", 
    "_getCompatible", 
    "avgDamage", 
    "avgDamagePerSecond", 
    "avgMutableDamage", 
    "avgPiercingPower", 
    "caliber", 
    "compatibles", 
    "criticalHitChance", 
    "damage", 
    "explosionRadius", 
    "getParamsDict", 
    "isBasic", 
    "maxShotDistance", 
    "normalizationAngle", 
    "penetrationLoss", 
    "piercingPower", 
    "piercingPowerTable", 
    "ricochetAngle", 
    "screensArmorMultiplier", 
    "shotSpeed", 
    "stunDurationList", 
    "stunMaxDuration", 
    "stunMinDuration"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__getShellDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__getShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__isModernHE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._extractRawParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgDamagePerSecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.caliber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.compatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.criticalHitChance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.damage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.explosionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Visual Effects, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.isBasic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.maxShotDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.normalizationAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.penetrationLoss

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.piercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.piercingPowerTable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.ricochetAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.screensArmorMultiplier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** User Interface, Armor and Protection, Ballistics and Shells, Battle Logic

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.shotSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunDurationList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunMaxDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunMinDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.ShellParams"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.game_control.battle_royale_controller.TimerNotifier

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.game_control.battle_royale_controller.TimerNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_controller.TimerNotifier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### battle_royale.gui.game_control.battle_royale_controller.VIEW_ALIAS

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

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.gui.game_control.battle_royale_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### battle_royale.gui.game_control.battle_royale_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.isBattleRoyale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_controller.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.game_control.battle_royale_controller.partial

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> season_common (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **INHERITS** -> gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunMaxDuration (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.caliber (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams._getCompatible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__getShellDescriptor (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.getParamsDict (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.normalizationAngle (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.penetrationLoss (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.piercingPower (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.explosionRadius (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgDamagePerSecond (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams._extractRawParams (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.ricochetAngle (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.compatibles (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__isModernHE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.shotSpeed (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.criticalHitChance (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.isBasic (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.screensArmorMultiplier (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunDurationList (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.stunMinDuration (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.damage (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.piercingPowerTable (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.maxShotDistance (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams._ShellParams__getShellType (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgPiercingPower (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgDamage (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ShellParams - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ShellParams.avgMutableDamage (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller.ProfilePageEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ProfileStatisticEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyalePerfProblems - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__compactDescrToSwitchValue (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.activate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.deactivate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__switchRuValue (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__isRuRealm (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BRVoiceOverController._BRVoiceOverController__updateBattleSwitches (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.PROFILE_DROPDOWN_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> json (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNotifications (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setManualData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._getValue (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setCounters (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFavorites (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearCache (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getCounters (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setNotifications (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._readSection (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._readUserSection (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getFilter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.rebindKey (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.convert (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setFavorites (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setFilter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getManualData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings._setValue (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller.SELECTOR_BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason - **INHERITS** -> season_common.GameSeason (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSeason._buildCycle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleSubMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._make (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._replace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints.points (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints._asdict (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleProgressionPoints.lastInRange (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isDynCompound (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.toMoneyTuple (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isSpecCompound (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.DynamicMoney - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.DynamicMoney.isCompound (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BATTLE_ROYALE_GAME_LIMIT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_controller.TimerNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.TimerNotifier - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._createSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getTimer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getHostList (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.SeasonProvider - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller.PeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.PeriodType - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.PeriodType._member_type_ (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IBattleRoyaleController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateBalanceCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getCachedSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__resetTimer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerNotifier (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._doLeaveBattleRoyalePrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onCheckSceneChange (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileTechniqueSelectBattlesType (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onLobbyInited (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__disableRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getModeSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateDynamicCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileStatisticDispose (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__tokenIsValid (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileTechniqueDispose (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerUpdate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getProgressionPointsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateEquipmentCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onEventNotification (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onChangeProfileAlias (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getPlayerLevelInfo (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__serverSettingsChangeBrowserHandler (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateRoyaleSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onSelectVehicleInHangar (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__timerTick (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onServerSettingsChanged (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectBattleRoyaleTournamentPrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getTournamentBannerAvailability (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onVehicleChanged (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__analyzeClientSystem (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getBattleRoyaleSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectBattleRoyalePrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__enableRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__isBattleRoyaleTournamentMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateRoyale (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__initBalanceCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__updateTournamentBannerState (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__clearClientValues (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getIntroVideoURL (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__progressionPointsConfig (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__getTournamentBannerTimerDelta (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__onProfileStatisticSelectBattlesType (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__eventAvailabilityUpdate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._BattleRoyaleController__doSelectRandomPrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController._createSeason (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig - **INHERITS** -> helpers.server_settings.BattleRoyaleConfig (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.defaults (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.asDict (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig.replace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleConfig._BattleRoyaleConfig__packStpCoinAwardConfig (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.space (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.destroy (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isPremium (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceID (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spacePath (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.inited (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpace - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.Configs - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.Configs._member_type_ (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.HARDWARE_SCORE_PARAMS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.NONE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.SHELL (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.SECRET (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.BADGE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.ALL (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.ProfileTechniqueEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.scale (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.formatters (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IGuiLoader.tutorial (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleModeState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleModeState - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.BattleRoyaleModeState._member_type_ (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IPrbListener.stopPrbListening (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IPrbListener.prbEntity (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_controller.IPrbListener.prbDispatcher (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_controller.IPrbListener - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IPrbListener.startPrbListening (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.Notifiable.startNotification (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.Notifiable.addNotificators (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.Notifiable.clearNotification (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.Notifiable.stopNotification (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.Notifiable - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.Notifiable.addNotificator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_controller.AmmoTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.groupby - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.groupby - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.groupby.next (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_controller.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)