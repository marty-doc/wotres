# battle_royale.gui.impl.lobby.views.event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.event_banner
- **Objects:** 153
- **Updated:** 2026-12-02 10:57:43

## Objects

### battle_royale.gui.impl.lobby.views.event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "BATTLE_ROYALE_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "BannerTooltipView", 
    "BattleRoyaleEventBanner", 
    "BattleRoyaleModeState", 
    "EventBannerState", 
    "EventBannersContainer", 
    "IBattleRoyaleController", 
    "IEventsService", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "StandardEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getCurrentLocalServerTimestamp", 
    "isBattleRoyaleEntryPointAvailable", 
    "isKnownBattleType", 
    "selectorUtils", 
    "setBattleTypeAsUnknown"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BATTLE_ROYALE_BANNER_FIRST_APPEARANCE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleRoyaleBannerFirstAppearanceTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BannerTooltipView__battleController", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "NAME", 
    "_BattleRoyaleEventBanner__battleRoyaleController", 
    "_BattleRoyaleEventBanner__eventsService", 
    "_onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CeasefireAllServers", 
    "CeasefireCurrentServer", 
    "Finished", 
    "Regular", 
    "Unavailable", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleModeState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleModeState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.EventBannerState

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.IEventsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.SELECTOR_BATTLE_TYPES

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, File System and Packages

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, File System and Packages

### battle_royale.gui.impl.lobby.views.event_banner.getCurrentLocalServerTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.isBattleRoyaleEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.isKnownBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.event_banner.setBattleTypeAsUnknown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

## Relationships

- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner._onUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.introDescription (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onAppear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.playAppearAnim (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.isMode (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.borderColor (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.bannerState (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.inProgressDescription (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.timerValue (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner.onDisappear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.SELECTOR_BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.title (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.BannerTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleModeState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleModeState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleModeState._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.EventBannersContainer.events (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setManualData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._getValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setCounters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearCache (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getCounters (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._readSection (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getFilter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.convert (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setFilter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getManualData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings._setValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.onSettingsChanging (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.EventBannerState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.EventBannerState._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IEventsService.updateEntries (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IEventsService.finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IEventsService.getEntries (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IEventsService.stopListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IEventsService.getEntryData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.event_banner.IEventsService.startListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.event_banner.IEventsService - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.event_banner.IEventsService.isAvailable (Runtime property descriptor)