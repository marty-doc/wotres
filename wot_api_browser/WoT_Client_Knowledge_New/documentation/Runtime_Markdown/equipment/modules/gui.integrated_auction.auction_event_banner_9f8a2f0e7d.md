# gui.integrated_auction.auction_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.integrated_auction.auction_event_banner
- **Objects:** 129
- **Updated:** 2026-12-02 11:14:21

## Objects

### gui.integrated_auction.auction_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/integrated_auction/auction_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AUCTION_ENTRY_POINT_NAME", 
    "AccountSettings", 
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannersContainer", 
    "IEventsService", 
    "INTEGRATED_AUCTION_FIRST_APPEARANCE_TIMESTAMP", 
    "INTEGRATED_AUCTION_INTRO_CLICK_TIMESTAMP", 
    "IntegratedAuctionEventBanner", 
    "Notifiable", 
    "R", 
    "SimpleNotifier", 
    "StandardEventBanner", 
    "backport", 
    "dependency", 
    "getIntegratedAuctionUrl", 
    "getServerUTCTime", 
    "getTimestampByStrDate", 
    "isAuctionEventBannerAvailable", 
    "showShop"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.AUCTION_ENTRY_POINT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

IntegratedAuctionEntryPont

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.AccountSettings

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

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### gui.integrated_auction.auction_event_banner.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### gui.integrated_auction.auction_event_banner.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### gui.integrated_auction.auction_event_banner.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### gui.integrated_auction.auction_event_banner.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input, Resources and Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### gui.integrated_auction.auction_event_banner.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.auction_event_banner.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### gui.integrated_auction.auction_event_banner.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.EventBannerState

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

### gui.integrated_auction.auction_event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_EventBannerTooltip__eventService", 
    "_EventBannerTooltip__getAuctionStart", 
    "_EventBannerTooltip__getIsAvailable", 
    "_EventBannerTooltip__getTimerValue", 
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

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getAuctionStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.integrated_auction.auction_event_banner.EventBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannerTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### gui.integrated_auction.auction_event_banner.EventBannersContainer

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

### gui.integrated_auction.auction_event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IEventsService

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

### gui.integrated_auction.auction_event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.INTEGRATED_AUCTION_FIRST_APPEARANCE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

integratedAuctionBannerFirstAppearanceTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.INTEGRATED_AUCTION_INTRO_CLICK_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

integratedAuctionBannerIntroClickTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_IntegratedAuctionEventBanner__auctionStart", 
    "_IntegratedAuctionEventBanner__eventsService", 
    "_IntegratedAuctionEventBanner__getState", 
    "_IntegratedAuctionEventBanner__getTimeToUpdate", 
    "_IntegratedAuctionEventBanner__onUpdate", 
    "_IntegratedAuctionEventBanner__timeRemaining", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerText", 
    "timerValue"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__auctionStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getTimeToUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__timeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Animation, Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Timers and Scheduling

### gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.integrated_auction.auction_event_banner.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.integrated_auction.auction_event_banner.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.integrated_auction.auction_event_banner.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.integrated_auction.auction_event_banner.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### gui.integrated_auction.auction_event_banner.SimpleNotifier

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

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.SimpleNotifier"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.integrated_auction.auction_event_banner.StandardEventBanner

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

### gui.integrated_auction.auction_event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.integrated_auction.auction_event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Timers and Scheduling

### gui.integrated_auction.auction_event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.integrated_auction.auction_event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.auction_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### gui.integrated_auction.auction_event_banner.getIntegratedAuctionUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.getTimestampByStrDate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.isAuctionEventBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.integrated_auction.auction_event_banner.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

## Relationships

- gui.integrated_auction.auction_event_banner.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.SimpleNotifier - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.EventBannerState - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannerTooltip._onLoading (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getIsAvailable (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.EventBannerTooltip.viewModel (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getTimerValue (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannerTooltip - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannerTooltip._EventBannerTooltip__getAuctionStart (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.integrated_auction.auction_event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IEventsService.finalize (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IEventsService.getEntries (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IEventsService.stopListening (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IEventsService.startListening (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IEventsService - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.Notifiable - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.Notifiable.startNotification (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.Notifiable.addNotificators (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.Notifiable.clearNotification (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.Notifiable.stopNotification (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.Notifiable - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.Notifiable.addNotificator (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.EventBannersContainer.events (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__auctionStart (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getTimeToUpdate (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onClick (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__onUpdate (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.playAppearAnim (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.timerText (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.borderColor (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.prepare (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.bannerState (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.createToolTipContent (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getState (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_PROPERTY** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.timerValue (Runtime property descriptor)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__timeRemaining (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.IntegratedAuctionEventBanner.onDisappear (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setManualData (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._getValue (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setCounters (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.clearCache (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getCounters (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._readSection (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getFilter (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.convert (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setFilter (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getManualData (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings._setValue (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.integrated_auction.auction_event_banner.AccountSettings - **DECLARES_METHOD** -> gui.integrated_auction.auction_event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)