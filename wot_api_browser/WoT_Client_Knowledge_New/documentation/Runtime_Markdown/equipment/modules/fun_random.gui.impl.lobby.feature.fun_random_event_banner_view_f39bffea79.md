# fun_random.gui.impl.lobby.feature.fun_random_event_banner_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.feature.fun_random_event_banner_view
- **Objects:** 171
- **Updated:** 2026-12-02 10:59:39

## Objects

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_event_banner_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AccountSettings", 
    "EventBannerState", 
    "EventBannersContainer", 
    "FUNRANDOM_ALIASES", 
    "FUN_RANDOM_BANNER_LAST_VISIBLE_PROGRESSION_NAME", 
    "FUN_RANDOM_BANNER_LAST_VISITED_SEASON_BORDER", 
    "FunAssetPacksMixin", 
    "FunProgressionWatcher", 
    "FunRandomEntryPointTooltipView", 
    "FunRandomEventBannerView", 
    "FunSubModesState", 
    "FunSubModesWatcher", 
    "IEventsService", 
    "IFunRandomController", 
    "StandardEventBanner", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "getFunRandomEventState", 
    "isFunRandomEntryPointAvailable", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings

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

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Statistics and Analytics, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Social Features and Communication

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Social Features and Communication

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Statistics and Analytics, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Controls and Input, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Statistics and Analytics, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Social Features and Communication

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings"
}

**Additional Topics:** User Interface, Statistics and Analytics, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannerState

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

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannerState"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer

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

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FUNRANDOM_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FUN_RANDOM_BANNER_LAST_VISIBLE_PROGRESSION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomBannerLastVisibleProgressionName

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FUN_RANDOM_BANNER_LAST_VISITED_SEASON_BORDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomBannerLastVisitedSeasonBorder

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "NAME", 
    "_FunRandomEventBannerView__eventsService", 
    "_FunRandomEventBannerView__onSelectFunRandom", 
    "_FunRandomEventBannerView__onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView._FunRandomEventBannerView__onSelectFunRandom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView._FunRandomEventBannerView__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers, File System and Packages

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers, Timers and Scheduling

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView"
}

**Additional Topics:** User Interface, Events and Handlers, File System and Packages

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService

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

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Vehicles

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Resources and Configuration, Battle Modes and Scenarios, Entities and Components

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Vehicles

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Vehicles

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner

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

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers, File System and Packages

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers, Localization and Text, Timers and Scheduling

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers, Timers and Scheduling

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner"
}

**Additional Topics:** User Interface, Events and Handlers, File System and Packages

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.getFunRandomEventState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (status)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.isFunRandomEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

## Relationships

- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.introDescription (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.iconsPath (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.eventEndDate (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.eventStartDate (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.isMode (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.borderColor (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.hasRewards (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.title (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.bannerState (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.fillModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.timerValue (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.videosPath (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.StandardEventBanner.timerText (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.updateEntries (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.getEntries (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.stopListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.getEntryData (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.startListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IEventsService.isAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FUNRANDOM_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEntryPointTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.getEventBanner (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannersContainer.events (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.iconsPath (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.introDescription (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView._FunRandomEventBannerView__onSelectFunRandom (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.onClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.eventEndDate (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.onAppear (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView._FunRandomEventBannerView__onUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.playAppearAnim (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.isMode (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.borderColor (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.prepare (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.title (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.bannerState (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.inProgressDescription (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.timerValue (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.eventStartDate (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.videosPath (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunRandomEventBannerView.onDisappear (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.FunSubModesState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannerState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_event_banner_view.EventBannerState._initialize (Runtime class dictionary)