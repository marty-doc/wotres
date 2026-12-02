# comp7_core.gui.impl.lobby.event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.gui.impl.lobby.event_banner
- **Objects:** 112
- **Updated:** 2026-12-02 10:58:33

## Objects

### comp7_core.gui.impl.lobby.event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "Comp7CoreEventBanner", 
    "EventBannerState", 
    "EventBannersContainer", 
    "IEventsService", 
    "StandardEventBanner", 
    "absolute_import", 
    "comp7_core_shared", 
    "dependency", 
    "getCurrentLocalServerTimestamp", 
    "int2roman", 
    "selectorUtils"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.AccountSettings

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

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### comp7_core.gui.impl.lobby.event_banner.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_Comp7CoreEventBanner__eventsService", 
    "_Comp7CoreEventBanner__onUpdate", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "_vehicleLevel", 
    "bannerState", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "isEntryPointAvailable", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._selectorBattleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._vehicleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modeCtrl=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### comp7_core.gui.impl.lobby.event_banner.EventBannerState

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

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer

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

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.IEventsService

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

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Timers and Scheduling

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### comp7_core.gui.impl.lobby.event_banner.getCurrentLocalServerTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### comp7_core.gui.impl.lobby.event_banner.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- comp7_core.gui.impl.lobby.event_banner - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.event_banner - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.EventBannersContainer.events (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.title (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setManualData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._getValue (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setCounters (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearCache (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getCounters (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._readSection (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getFilter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.convert (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setFilter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getManualData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings._setValue (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.EventBannerState - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.EventBannerState._initialize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.IEventsService.updateEntries (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.IEventsService.finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.IEventsService.getEntries (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.IEventsService.stopListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.IEventsService.getEntryData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.IEventsService.startListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.IEventsService - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.IEventsService.isAvailable (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._vehicleLevel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onClick (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.eventEndDate (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onAppear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._seasonStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.playAppearAnim (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.isMode (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.prepare (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._modeController (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.bannerState (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.createToolTipContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._selectorBattleType (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.timerValue (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.eventStartDate (Runtime property descriptor)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner.onDisappear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._selectMode (Runtime class dictionary)
- comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate (Runtime class dictionary)