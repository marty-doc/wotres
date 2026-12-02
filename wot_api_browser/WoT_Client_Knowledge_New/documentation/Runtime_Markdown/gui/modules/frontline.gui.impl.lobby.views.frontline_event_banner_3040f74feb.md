# frontline.gui.impl.lobby.views.frontline_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.lobby.views.frontline_event_banner
- **Objects:** 197
- **Updated:** 2026-12-02 10:59:15

## Objects

### frontline.gui.impl.lobby.views.frontline_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "BannerTooltipView", 
    "EPICBATTLES_ALIASES", 
    "EventBannerState", 
    "EventBannersContainer", 
    "FRONTLINE_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "FRONTLINE_BANNER_INTRO_CLICK_TIMESTAMP", 
    "FrontlineEventBanner", 
    "FrontlineState", 
    "IEpicBattleMetaGameController", 
    "IEventsService", 
    "PrimeTimeStatus", 
    "STATES_MAP", 
    "StandardEventBanner", 
    "absolute_import", 
    "dependency", 
    "getFrontlineState", 
    "isEpicBattlesEntryPointAvailable", 
    "isHangarAvailable", 
    "showEpicRewardsSelectionWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Social Features and Communication

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Vehicles

### frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BannerTooltipView__epicController", 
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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EPICBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EPIC_BATTLES_ENTRY_POINT", 
    "EPIC_BATTLES_PRIME_TIME_ALIAS", 
    "EPIC_BATTLES_PROGRESS_INFO_ALIAS", 
    "EPIC_BATTLES_VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EventBannerState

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.EventBannerState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FRONTLINE_BANNER_FIRST_APPEARANCE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

frontlineBannerFirstAppearanceTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FRONTLINE_BANNER_INTRO_CLICK_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

frontlineBannerIntroClickTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NAME", 
    "_FrontlineEventBanner__epicController", 
    "_FrontlineEventBanner__eventsService", 
    "_FrontlineEventBanner__onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "hasRewards", 
    "isMode", 
    "onAppear", 
    "onAppearAnimationPlayed", 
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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner._FrontlineEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ANNOUNCE", 
    "FINISHED", 
    "FROZEN", 
    "INTRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Timers and Scheduling

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages

### frontline.gui.impl.lobby.views.frontline_event_banner.getFrontlineState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.isEpicBattlesEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_event_banner.isHangarAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### frontline.gui.impl.lobby.views.frontline_event_banner.showEpicRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (onRewardsReceivedCallback=, onCloseCallback=, onLoadedCallback=, isAutoDestroyWindowsOnReceivedRewards=True, level=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner._FrontlineEventBanner__onUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.onClick (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.eventEndDate (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.onAppear (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.isMode (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.borderColor (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.hasRewards (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.playAppearAnim (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.bannerState (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.timerValue (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.prepare (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.eventStartDate (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineEventBanner.onDisappear (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.BannerTooltipView.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.title (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setManualData (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._getValue (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setCounters (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.clearCache (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getCounters (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._readSection (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getFilter (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.convert (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setFilter (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getManualData (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings._setValue (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.onSettingsChanging (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.EPICBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.FrontlineState._member_type_ (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.EventBannersContainer.events (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.views.frontline_event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.EventBannerState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.EventBannerState._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.getEntries (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.stopListening (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.startListening (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_event_banner.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)