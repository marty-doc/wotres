# holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner
- **Objects:** 174
- **Updated:** 2026-12-02 11:19:37

## Objects

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/holiday_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AccountSettings", 
    "CustomEventBanner", 
    "Event", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HOEntryPointBannerTooltip", 
    "HoHangarBannerModel", 
    "HolidayEventBanner", 
    "HolidayOps", 
    "IEventsService", 
    "IHolidayOpsController", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "dependency", 
    "getHOGeneralConfig", 
    "setHolidayOpsSetting", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings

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

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Vehicles

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Vehicles

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Vehicles

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fillModel", 
    "getPluginPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner.getPluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_HOEntryPointBannerTooltip__hoController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRewards", 
    "_onLoading", 
    "_pickState", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tx, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._pickState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, currentPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getCurrentPoints", 
    "getIsRomanNumbersAllowed", 
    "getLevel", 
    "getMaxPoints", 
    "getPosition", 
    "onClick", 
    "setCurrentPoints", 
    "setIsRomanNumbersAllowed", 
    "setLevel", 
    "setMaxPoints", 
    "setPosition"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model.EventBannerModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getIsRomanNumbersAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setIsRomanNumbersAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NAME", 
    "_HolidayEventBanner__eventsService", 
    "_HolidayEventBanner__hoController", 
    "_HolidayEventBanner__onServerSettingsChanged", 
    "_HolidayEventBanner__onUpdate", 
    "createToolTipContent", 
    "fillModel", 
    "getPluginPath", 
    "isEntryPointAvailable", 
    "onAppear", 
    "onAppearAnimationPlayed", 
    "onDisappear", 
    "onUpdateFinished", 
    "onVisibilityChanged", 
    "playAppearAnim", 
    "prepare", 
    "startPersistentListening", 
    "stopPersistentListening"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.custom_event_banner.CustomEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner._HolidayEventBanner__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner._HolidayEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.getPluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Animation, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onUpdateFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.stopPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayOps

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

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController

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

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Entities and Components, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.setHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model.EventBannerModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.getPosition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HoHangarBannerModel.setMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.CustomEventBanner.getPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannersContainer.events (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.updateEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.getEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.getEntryData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.IEventsService.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.EventBannerState._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._fillRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HOEntryPointBannerTooltip._pickState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setManualData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setCounters (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFavorites (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearCache (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getCounters (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._readSection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._readUserSection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getFilter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.rebindKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.convert (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setFavorites (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setFilter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getManualData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.onSettingsChanging (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.Event.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.custom_event_banner.CustomEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.isEntryPointAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onAppear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner._HolidayEventBanner__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.getPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.stopPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onUpdateFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.playAppearAnim (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner._HolidayEventBanner__onUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onVisibilityChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.holiday_banner.HolidayEventBanner.onDisappear (Runtime class dictionary)