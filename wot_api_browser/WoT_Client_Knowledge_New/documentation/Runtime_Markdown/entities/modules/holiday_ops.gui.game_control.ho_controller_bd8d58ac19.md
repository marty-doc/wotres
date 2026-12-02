# holiday_ops.gui.game_control.ho_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.ho_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:18:32

## Objects

### holiday_ops.gui.game_control.ho_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "AccountSettings", 
    "CONFIG_NAME", 
    "CallbackDelayer", 
    "CurrentHOConstants", 
    "CustomizationObjects", 
    "CustomizationObjectsHelper", 
    "DAYS_BETWEEN_FRIEND_TAB_REMINDER", 
    "DAY_END_TIME", 
    "DAY_START_TIME", 
    "EVENT_STATE", 
    "EnvironmentState", 
    "Event", 
    "EventManager", 
    "FriendRequester", 
    "GuestsQuestsTokens", 
    "GuiGlobalSpaceID", 
    "HOCurrenciesHelper", 
    "HOSacksHelper", 
    "HOSurpriseBannerHelper", 
    "HOWidgetTopMenu", 
    "HangToyProcessor", 
    "HolidayOps", 
    "HolidayOpsAtmospherePresenter", 
    "HolidayOpsController", 
    "HolidayOpsNavigationHelper", 
    "HolidayOpsObserver", 
    "HolidayOpsServerSettings", 
    "HolidayOpsSoundStates", 
    "HolidayOpsSoundVars", 
    "HolidayOpsSysMessages", 
    "IAppLoader", 
    "IEventsCache", 
    "IFestivityFactory", 
    "IFriendServiceController", 
    "IGlobalListener", 
    "IHangarSpace", 
    "IHeroTankController", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "IPlatoonController", 
    "ISystemMessages", 
    "LevelInfo", 
    "LootBoxNotificationHelper", 
    "Math", 
    "Milestones", 
    "NotificationPriorityLevel", 
    "PET_TOKEN", 
    "R", 
    "ResourceCollectingHelper", 
    "SoundGroups", 
    "SyncDataKeys", 
    "SystemMessages", 
    "TOY_TYPES_BY_OBJECT", 
    "YEARS", 
    "YEARS_INFO", 
    "_HangarFlag", 
    "_STATE_SYS_MESSAGES", 
    "_STATE_TRANSITION_SYS_MESSAGES", 
    "_getState", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "datetime", 
    "dependency", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getHolidayOpsSetting", 
    "getLevelIndexes", 
    "getLobbyStateMachine", 
    "getToyMask", 
    "holiday_ops", 
    "isCollectionReceived", 
    "logging", 
    "namedtuple", 
    "registerSurpriseBanner", 
    "setHolidayOpsSetting", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.AccountSettings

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

### holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### holiday_ops.gui.game_control.ho_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### holiday_ops.gui.game_control.ho_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.game_control.ho_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### holiday_ops.gui.game_control.ho_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.DAYS_BETWEEN_FRIEND_TAB_REMINDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.DAY_END_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

19

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.DAY_START_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.EVENT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ENABLED", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.GuiGlobalSpaceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_HOCurrenciesHelper__addEventHandlers", 
    "_HOCurrenciesHelper__initBalanceCurrencies", 
    "_HOCurrenciesHelper__itemsCache", 
    "_HOCurrenciesHelper__onTokensChanged", 
    "_HOCurrenciesHelper__removeEventHandlers", 
    "_HOCurrenciesHelper__updateBalanceCurrencies", 
    "_HOCurrenciesHelper__updateCoinsCount", 
    "_HOCurrenciesHelper__updateDynamicCurrencies", 
    "calculateInitialValueByReceived", 
    "clear", 
    "getCoins", 
    "getCoinsCount", 
    "getResourceBalance", 
    "getResourceConverterCoefficients", 
    "getResourcesBalance", 
    "onLobbyInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__addEventHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__initBalanceCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__onTokensChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__removeEventHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__updateBalanceCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__updateCoinsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__updateDynamicCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.calculateInitialValueByReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getCoinsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getResourceBalance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getResourceConverterCoefficients

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getResourcesBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HOSurpriseBannerHelper__addEventHandlers", 
    "_HOSurpriseBannerHelper__eventsCache", 
    "_HOSurpriseBannerHelper__getSurpriseTokenQuest", 
    "_HOSurpriseBannerHelper__getTimer", 
    "_HOSurpriseBannerHelper__hoController", 
    "_HOSurpriseBannerHelper__lobbyContext", 
    "_HOSurpriseBannerHelper__onServerSettingsChanged", 
    "_HOSurpriseBannerHelper__onTokensChanged", 
    "_HOSurpriseBannerHelper__removeEventHandlers", 
    "_HOSurpriseBannerHelper__timerUpdate", 
    "_HOSurpriseBannerHelper__update", 
    "clear", 
    "getBannerState", 
    "isEntryPointAvailable", 
    "onLobbyInited", 
    "surpriseToken"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__addEventHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getSurpriseTokenQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onTokensChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__removeEventHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.getBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.surpriseToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HOWidgetTopMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_controller.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HolidayOpsNavigationHelper__onSwitchEvent", 
    "clear", 
    "hangarSpace", 
    "onLobbyInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper._HolidayOpsNavigationHelper__onSwitchEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_HolidayOpsServerSettings__getHOConfig", 
    "_HolidayOpsServerSettings__lobbyContext", 
    "_HolidayOpsServerSettings__onServerSettingsChanged", 
    "_HolidayOpsServerSettings__setInitialValues", 
    "_HolidayOpsServerSettings__update", 
    "fini", 
    "getBattleBonusConfig", 
    "getCelebrityConfig", 
    "getGeneralConfig", 
    "getGiftMachineConfig", 
    "getGuestsQuestsConfig", 
    "getMarketplaceConfig", 
    "getMasteryChallengeRewardConfig", 
    "getObjectsConfig", 
    "getPiggyBank", 
    "getResourceCollectingConfig", 
    "getSackOwnerConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings._HolidayOpsServerSettings__getHOConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings._HolidayOpsServerSettings__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings._HolidayOpsServerSettings__setInitialValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings._HolidayOpsServerSettings__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getBattleBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getCelebrityConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getGiftMachineConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getGuestsQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getMarketplaceConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getMasteryChallengeRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getObjectsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getPiggyBank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getResourceCollectingConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getSackOwnerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsSoundStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_HQ", 
    "CHALLENGE", 
    "FAIR", 
    "FRIENDS", 
    "FRIEND_HANGAR", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "HANGAR", 
    "HANGAR_VENDOR", 
    "HANGAR_VENDOR_ANIM", 
    "HANGAR_VENDOR_ANIM_OFF", 
    "HANGAR_VENDOR_ANIM_ON", 
    "HANGAR_VENDOR_MAIN", 
    "HANGAR_VENDOR_SHOP", 
    "MARKETPLACE", 
    "RESOURCES", 
    "REWARDS_LEVELS", 
    "SACK_OWNER", 
    "SNOWTANK", 
    "STATE_CELEBRITY", 
    "STATE_OVERLAY_HANGAR_GENERAL", 
    "STATE_OVERLAY_HANGAR_GENERAL_OFF", 
    "STATE_OVERLAY_HANGAR_GENERAL_ON", 
    "TOYS", 
    "TREE", 
    "UNDER_SPACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.HolidayOpsSoundVars

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "RTPC_LEVEL_ATMOSPHERE", 
    "STATE_NEWYEAR_PLACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache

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

### holiday_ops.gui.game_control.ho_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.IPlatoonController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.LevelInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_LevelInfo__bonusProcessing", 
    "_LevelInfo__bonuses", 
    "_LevelInfo__eventsCache", 
    "_LevelInfo__hoController", 
    "_LevelInfo__level", 
    "_LevelInfo__questID", 
    "_LevelInfo__tankmanInfo", 
    "_LevelInfo__tankmanToken", 
    "getBonuses", 
    "getTankmanInfo", 
    "hasTankSlot", 
    "hasTankman", 
    "isAchieved", 
    "isCurrent", 
    "isLastLevel", 
    "isQuestCompleted", 
    "level", 
    "updateBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.LevelInfo._LevelInfo__bonusProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_controller.LevelInfo.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.LevelInfo.getTankmanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_controller.LevelInfo.hasTankSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_controller.LevelInfo.hasTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_controller.LevelInfo.isAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.LevelInfo.isCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.LevelInfo.isLastLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.LevelInfo.isQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_controller.LevelInfo.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.LevelInfo.updateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.LevelInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.NotificationPriorityLevel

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

### holiday_ops.gui.game_control.ho_controller.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_controller.PET_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:pet_obtained

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.SyncDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.YEARS_INFO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller._HangarFlag

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_HangarFlag(icon, iconDisabled, flagBackground)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flagBackground", 
    "icon", 
    "iconDisabled"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller._HangarFlag._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller._HangarFlag"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller._HangarFlag._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _HangarFlag object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller._HangarFlag"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller._HangarFlag._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _HangarFlag object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller._HangarFlag"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller._HangarFlag.flagBackground

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller._HangarFlag"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller._HangarFlag.icon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller._HangarFlag"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller._HangarFlag.iconDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_controller._HangarFlag"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_controller._getState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.game_control.ho_controller.datetime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.game_control.ho_controller.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_controller.datetime"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_controller.getToyMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toyID, year)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.isCollectionReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (yearName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.registerSurpriseBanner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.setHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- holiday_ops.gui.game_control.ho_controller._HangarFlag - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller._HangarFlag - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller._HangarFlag._make (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller._HangarFlag - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller._HangarFlag._replace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller._HangarFlag - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller._HangarFlag._asdict (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller._HangarFlag - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller._HangarFlag.iconDisabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller._HangarFlag - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller._HangarFlag.flagBackground (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller._HangarFlag - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller._HangarFlag.icon (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getResourceCollectingConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getMasteryChallengeRewardConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getPiggyBank (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getMarketplaceConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings._HolidayOpsServerSettings__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getObjectsConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings._HolidayOpsServerSettings__update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getBattleBonusConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings._HolidayOpsServerSettings__setInitialValues (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getGeneralConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getCelebrityConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getSackOwnerConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings._HolidayOpsServerSettings__getHOConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsServerSettings.getGiftMachineConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onTokensChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getSurpriseTokenQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.isEntryPointAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.surpriseToken (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getTimer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__timerUpdate (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper.getBannerState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__addEventHandlers (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSurpriseBannerHelper._HOSurpriseBannerHelper__removeEventHandlers (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getResourcesBalance (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__initBalanceCurrencies (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getCoinsCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getResourceBalance (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getCoins (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__onTokensChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__removeEventHandlers (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__addEventHandlers (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__updateCoinsCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__updateDynamicCurrencies (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOCurrenciesHelper._HOCurrenciesHelper__updateBalanceCurrencies (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.isoformat (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.ctime (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.replace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.utctimetuple (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.utcoffset (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.utcnow (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.date (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.now (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.dst (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.astimezone (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.strptime (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.fromtimestamp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.utcfromtimestamp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.combine (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.timetuple (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.time (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.timetz (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.datetime - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.datetime.tzname (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller.SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> Math (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- holiday_ops.gui.game_control.ho_controller.EVENT_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.start (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.getTankmanInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.updateBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.hasTankman (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.isCurrent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.getBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.isAchieved (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.isLastLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo._LevelInfo__bonusProcessing (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.isQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.level (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LevelInfo - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LevelInfo.hasTankSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsNavigationHelper._HolidayOpsNavigationHelper__onSwitchEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSoundVars - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSoundStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setManualData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._getValue (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setCounters (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getFavorites (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.clearCache (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getCounters (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._readSection (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._readUserSection (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getFilter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.rebindKey (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.convert (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setFavorites (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setFilter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getManualData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings._setValue (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isInCoolDown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPrbEntity (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isInSearch (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getSquadManStates (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.canStartSearch (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.cancelSearch (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.createPlatoon (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.destroyUI (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.leavePlatoon (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isInQueue (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.startSearch (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getChannelController (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPopoverParams (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.setPopoverParams (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.isInPlatoon (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getPermissions (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getFunctionalState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IPlatoonController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IPlatoonController.getQueueType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **INHERITS** -> holiday_ops.requester.HORequester (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getVehicleBonusChoices (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getToyCollection (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getSlotsData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.FriendRequester._FriendRequester__friendHangarState (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getSelectedDiscounts (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getAtmPoints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getChosenXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getObjectsLevels (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.FriendRequester - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.FriendRequester.getResourceCollecting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__releaseAsync (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__onSpaceCreate (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__getCurrentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__onCollectingCooldownEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper.setIsCollectingAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__onResourceCollected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__switchState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__onFriendResourceCollected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__handleTimers (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__onClientUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__startAnim (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper.CollectingStates (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper.collect (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__on3DCooldownEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__onObjectStateChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper.getInitial3DState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__sendMenuResourcesLock (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper._ResourceCollectingHelper__wait (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ResourceCollectingHelper.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.Milestones - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.Milestones._member_type_ (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.EnvironmentState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper.getConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CustomizationObjectsHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CustomizationObjects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CallbackDelayer.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.setEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.setInteractive (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IHeroTankController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper._LootBoxNotificationHelper__timeTillNextNotification (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper._LootBoxNotificationHelper__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper._LootBoxNotificationHelper__notify (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper._LootBoxNotificationHelper__pushNewLootBoxesNotification (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.LootBoxNotificationHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **INHERITS** -> holiday_ops.skeletons.game_control.IHolidayOpsController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__getEventState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__setState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__disconnectLSM (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__storePlayerState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.switchEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__onEventsDataChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__restorePlayerState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__getCurrentToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__onSwitchView (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__getDefaultEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getAllToysDescrsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__onClientUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.addResource (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__onSpaceRefresh (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.addToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__eventsDataUpdate (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__updateFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.onLobbyStarted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__createLevels (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.hangToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._HolidayOpsController__showSystemMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController._onLoadingMilestoneReached (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.ho_controller.HangToyProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HangToyProcessor - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HangToyProcessor._request (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HangToyProcessor - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HangToyProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.YEARS - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS.getYearStrFromYearNum (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS.getYearNumFromYearStr (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.YEARS - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.YEARS.getFullYearNumFromYearStr (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.EventManager - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.EventManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.EventManager.register (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__parseAllSection (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__parseBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__parseOneOfSection (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__getSackLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__removeEventHandlers (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.getBoxBonusesInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__parseGroupsSection (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.getMissionsDescription (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__wrapToNyRandomResource (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.getAllBoxes (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__onTokensChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.getMissionsCountDown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.getMissionsCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.onOpenBox (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__buildSacksInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__requestLootBoxOpen (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__tokenFilterFn (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.getBoxPrices (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__addEventHandlers (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__buildLBoxBonusesInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper.getMissionsTotal (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HOSacksHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HOSacksHelper._HOSacksHelper__getSackToOpen (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFestivityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFestivityFactory.getProcessor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFestivityFactory.getController (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IFestivityFactory.getRequester (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages._make (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages.keyText (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages.priority (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages._replace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages._asdict (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.HolidayOpsSysMessages.type (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.changeSpace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.createBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.attachCursor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.createLobby (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.detachCursor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.showLobby (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.syncCursor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.getApp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.handleKey (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.IAppLoader - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.Event - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.Event.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_controller.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ISystemMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_controller.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_controller.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_controller.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)