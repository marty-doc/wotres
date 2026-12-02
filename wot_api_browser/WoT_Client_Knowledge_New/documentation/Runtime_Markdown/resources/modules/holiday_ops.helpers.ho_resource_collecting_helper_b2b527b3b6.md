# holiday_ops.helpers.ho_resource_collecting_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/holiday_ops.helpers.ho_resource_collecting_helper
- **Objects:** 288
- **Updated:** 2026-12-02 11:19:45

## Objects

### holiday_ops.helpers.ho_resource_collecting_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_resource_collecting_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "AccountSettings", 
    "AnimStoppingReasons", 
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BigWorld", 
    "BrokenPromiseError", 
    "CONST_CONTAINER", 
    "CallbackDelayer", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "Event", 
    "EventManager", 
    "HOObjects", 
    "HolidayOpsObjectStateObserver", 
    "IFriendServiceController", 
    "IHangarSpace", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ISettingsCore", 
    "LAST_LOGGED_SERVER_DAY", 
    "Resource", 
    "ResourceCollectingHelper", 
    "ResourcesEvent", 
    "SECONDS_IN_DAY", 
    "SyncDataKeys", 
    "SystemMessages", 
    "_logger", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "g_playerEvents", 
    "getAvgResourcesByCollecting", 
    "getCollectingCooldownTime", 
    "getCollectingDescr", 
    "getHOResourceCollectingConfig", 
    "getLobbyStateMachine", 
    "getNextCollectingDescr", 
    "getPossibleResourcesByCollectingFromFriend", 
    "getResourceCollectings", 
    "getSkippedDays", 
    "ho_time_utils", 
    "isCollectingAvailable", 
    "isExtraCollectingAvailable", 
    "logging", 
    "partial", 
    "time_utils", 
    "typing", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings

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

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Security and Validation, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.AnimStoppingReasons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CHANGE_OBJECT", 
    "CLEAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope.registerObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### holiday_ops.helpers.ho_resource_collecting_helper.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.Enum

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.Enum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.Enum"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.EventManager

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.ho_resource_collecting_helper.LAST_LOGGED_SERVER_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastLoggedServerDay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.Resource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AMBER", 
    "ANYRESOURCE", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.Resource._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.Resource"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "CollectingStates", 
    "_ResourceCollectingHelper__RESOURCE_ORDER", 
    "_ResourceCollectingHelper__VFX_TRIGGER_TEMPLATE", 
    "_ResourceCollectingHelper__friendService", 
    "_ResourceCollectingHelper__getCurrentState", 
    "_ResourceCollectingHelper__handleTimers", 
    "_ResourceCollectingHelper__hangarSpace", 
    "_ResourceCollectingHelper__itemsCache", 
    "_ResourceCollectingHelper__on3DCooldownEnd", 
    "_ResourceCollectingHelper__onClientUpdated", 
    "_ResourceCollectingHelper__onCollectingCooldownEnd", 
    "_ResourceCollectingHelper__onFriendHangarEnter", 
    "_ResourceCollectingHelper__onFriendHangarExit", 
    "_ResourceCollectingHelper__onFriendResourceCollected", 
    "_ResourceCollectingHelper__onObjectStateChanged", 
    "_ResourceCollectingHelper__onResourceCollected", 
    "_ResourceCollectingHelper__onSpaceCreate", 
    "_ResourceCollectingHelper__releaseAsync", 
    "_ResourceCollectingHelper__sendMenuResourcesLock", 
    "_ResourceCollectingHelper__settingsCore", 
    "_ResourceCollectingHelper__startAnim", 
    "_ResourceCollectingHelper__switchState", 
    "_ResourceCollectingHelper__wait", 
    "clear", 
    "collect", 
    "getInitial3DState", 
    "onLobbyInited", 
    "setIsCollectingAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.CollectingStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__getCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__handleTimers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__on3DCooldownEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onCollectingCooldownEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendResourceCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onObjectStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onResourceCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__releaseAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__sendMenuResourcesLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__startAnim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__switchState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.getInitial3DState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.setIsCollectingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.ResourcesEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FRIEND_RESOURCE_COLLECTED", 
    "RESOURCE_COLLECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.SECONDS_IN_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.SyncDataKeys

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### holiday_ops.helpers.ho_resource_collecting_helper.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.ho_resource_collecting_helper.getAvgResourcesByCollecting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.getCollectingCooldownTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.getCollectingDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.getHOResourceCollectingConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.getNextCollectingDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.getPossibleResourcesByCollectingFromFriend

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.ho_resource_collecting_helper.getResourceCollectings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.getSkippedDays

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.isCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.isExtraCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.partial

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.helpers.ho_resource_collecting_helper.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.ho_resource_collecting_helper.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.helpers.ho_resource_collecting_helper.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.Enum - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.Enum._member_type_ (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.Enum - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.Enum._convert (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.set (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent._cancel (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.is_set (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AsyncEvent.wait (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper.SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setManualData (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._getValue (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setCounters (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFavorites (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearCache (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getCounters (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._readSection (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._readUserSection (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getFilter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.rebindKey (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.convert (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setFavorites (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setFilter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getManualData (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings._setValue (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.HolidayOpsObjectStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__releaseAsync (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onSpaceCreate (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__getCurrentState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onCollectingCooldownEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.setIsCollectingAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onResourceCollected (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__switchState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onFriendResourceCollected (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__handleTimers (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onClientUpdated (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__startAnim (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.CollectingStates (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.collect (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__on3DCooldownEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__onObjectStateChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.getInitial3DState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__sendMenuResourcesLock (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper._ResourceCollectingHelper__wait (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ResourceCollectingHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.Resource - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.Resource - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.Resource._member_type_ (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.ResourcesEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.delayCallback (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CallbackDelayer.stopCallback (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper - **IMPORTS** -> holiday_ops.helpers.ho_time_utils (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.helpers.ho_resource_collecting_helper.AnimStoppingReasons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.getIterator (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.hasValue (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.ALL (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.CONST_CONTAINER.hasKey (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.AsyncScope.registerObject (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.Event - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.Event.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper.EventManager - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_resource_collecting_helper.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.helpers.ho_resource_collecting_helper.EventManager - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.EventManager.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper.EventManager - **DECLARES_METHOD** -> holiday_ops.helpers.ho_resource_collecting_helper.EventManager.register (Runtime class dictionary)
- holiday_ops.helpers.ho_resource_collecting_helper - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- holiday_ops.helpers.ho_resource_collecting_helper.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_resource_collecting_helper - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)