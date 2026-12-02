# open_bundle.gui.impl.lobby.event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.impl.lobby.event_banner
- **Objects:** 136
- **Updated:** 2026-12-02 11:22:20

## Objects

### open_bundle.gui.impl.lobby.event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/impl/lobby/event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannersContainer", 
    "IEventsService", 
    "IOpenBundleController", 
    "OPEN_BUNDLE_ENTRY_POINT_ANIMATION_SHOWN", 
    "OPEN_BUNDLE_ENTRY_POINT_NAME", 
    "OpenBundleEventBanner", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "findFirst", 
    "getBannerImagesPath", 
    "getDefaultTextResource", 
    "getTextResource", 
    "isEntryPointShown", 
    "isOpenBundleEntryPointAvailable", 
    "showOpenBundleMainView", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings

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

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, User Interface

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, User Interface

### open_bundle.gui.impl.lobby.event_banner.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.EventBannerState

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

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventBannerTooltip__openBundle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer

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

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IEventsService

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

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### open_bundle.gui.impl.lobby.event_banner.OPEN_BUNDLE_ENTRY_POINT_ANIMATION_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundleEntryAnimationShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OPEN_BUNDLE_ENTRY_POINT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

OpenBundleEntryPoint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_OpenBundleEventBanner__eventsService", 
    "_OpenBundleEventBanner__getState", 
    "_OpenBundleEventBanner__getText", 
    "_OpenBundleEventBanner__onUpdate", 
    "_OpenBundleEventBanner__openBundle", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerValue", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Timers and Scheduling

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Timers and Scheduling

### open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner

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

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases, Timers and Scheduling

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.getBannerImagesPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.getDefaultTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Resources and Configuration

### open_bundle.gui.impl.lobby.event_banner.isEntryPointShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.isOpenBundleEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### open_bundle.gui.impl.lobby.event_banner.showOpenBundleMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

## Relationships

- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setManualData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._getValue (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setCounters (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearCache (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getCounters (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._readSection (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getFilter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.convert (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setFilter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getManualData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings._setValue (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.onSettingsChanging (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.AccountSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.EventBannerTooltip.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.title (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.iconsPath (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.introDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__onUpdate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onClick (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onAppear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.playAppearAnim (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.borderColor (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.prepare (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.title (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.bannerState (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.inProgressDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__getText (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.timerValue (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner.onDisappear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.OpenBundleEventBanner._OpenBundleEventBanner__getState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.EventBannersContainer.events (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IEventsService.updateEntries (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IEventsService.finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IEventsService.getEntries (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IEventsService.stopListening (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IEventsService.getEntryData (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.IEventsService.startListening (Runtime class dictionary)
- open_bundle.gui.impl.lobby.event_banner.IEventsService - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.event_banner.IEventsService.isAvailable (Runtime property descriptor)
- open_bundle.gui.impl.lobby.event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.event_banner - **IMPORTS** -> typing (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.event_banner.EventBannerState - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.event_banner.EventBannerState._initialize (Runtime class dictionary)