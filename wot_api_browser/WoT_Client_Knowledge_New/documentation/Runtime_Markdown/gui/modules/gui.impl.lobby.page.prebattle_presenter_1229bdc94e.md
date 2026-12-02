# gui.impl.lobby.page.prebattle_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.prebattle_presenter
- **Objects:** 258
- **Updated:** 2026-12-02 11:12:49

## Objects

### gui.impl.lobby.page.prebattle_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/prebattle_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ACTIVE_TEST_PARTICIPATION_CONFIRMED", 
    "AccountSettings", 
    "CallbackDelayer", 
    "EVENT_BUS_SCOPE", 
    "IConnectionManager", 
    "IGlobalListener", 
    "ILobbyContext", 
    "IPlatoonController", 
    "PrbAction", 
    "PrebattleModel", 
    "PrebattlePresenter", 
    "REQUEST_TYPE", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "battle_selector_items", 
    "collectBattleButtonManualControl", 
    "constants", 
    "dependency", 
    "events", 
    "fillVehicleModel", 
    "findFirst", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "g_prbLoader", 
    "logging", 
    "showActiveTestConfirmDialog", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.ACTIVE_TEST_PARTICIPATION_CONFIRMED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

activeTestParticipateConfirmed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.AccountSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Resources and Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.page.prebattle_presenter.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.page.prebattle_presenter.CallbackDelayer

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.prebattle_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.IPlatoonController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "ACTION_ENABLED", 
    "BATTLE_EXIT_ACTION_TYPE", 
    "BATTLE_READY_ACTION_TYPE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "BATTLE_SESSION", 
    "BATTLE_START_ACTION_TYPE", 
    "BATTLE_STATE_IDLE", 
    "BATTLE_STATE_READY", 
    "BATTLE_STATE_SEARCHING", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "E_SPORT", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "PLAYER_CREATOR", 
    "PLAYER_READY", 
    "RANDOM", 
    "RANKED", 
    "READINESS_AVAILABLE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "_initialize", 
    "battleVehicle", 
    "getBattleButtonAlwaysOn", 
    "getBattleStatus", 
    "getBattleVehicleType", 
    "getCurrentMode", 
    "getCurrentModeId", 
    "getQueueType", 
    "getStates", 
    "getStatesType", 
    "onAction", 
    "setBattleButtonAlwaysOn", 
    "setBattleStatus", 
    "setCurrentMode", 
    "setCurrentModeId", 
    "setQueueType", 
    "setStates"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.battleVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getBattleButtonAlwaysOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getBattleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getBattleVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getCurrentMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getCurrentModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getStatesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setBattleButtonAlwaysOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setBattleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setCurrentMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setCurrentModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_PrebattlePresenter__connectionMgr", 
    "_PrebattlePresenter__getBattleStatus", 
    "_PrebattlePresenter__lobbyContext", 
    "_PrebattlePresenter__onControlsDisable", 
    "_PrebattlePresenter__onControlsEnable", 
    "_PrebattlePresenter__onSetPrebattleCoolDown", 
    "_PrebattlePresenter__onUpdatePrbControls", 
    "_PrebattlePresenter__platoonCtrl", 
    "_PrebattlePresenter__processMMActiveTestConfirm", 
    "_PrebattlePresenter__setBattleButtonAlwaysOn", 
    "_PrebattlePresenter__setStates", 
    "_PrebattlePresenter__setVehicleInfo", 
    "_PrebattlePresenter__startBattleHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onAction", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onPlatoonMembersUpdate", 
    "_onPrebattleUpdate", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__getBattleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsDisable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__startBattleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onPrebattleUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.page.prebattle_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.prebattle_presenter.ViewComponent"
}

### gui.impl.lobby.page.prebattle_presenter._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.page.prebattle_presenter.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.page.prebattle_presenter.collectBattleButtonManualControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.g_currentVehicle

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.page.prebattle_presenter.g_playerEvents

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.prebattle_presenter.showActiveTestConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.prebattle_presenter.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.page.prebattle_presenter.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.page.prebattle_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.isConnected (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.areaID (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.loginName (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.disconnect (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.url (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.databaseID (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__startBattleHandler (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onAction (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onPrebattleUpdate (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onArenaJoinFailure (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onKickedFromArena (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsDisable (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onKickedFromQueue (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onArenaCreated (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onEnqueueError (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsEnable (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setStates (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onEnqueued (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter._PrebattlePresenter__getBattleStatus (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter.onDequeued (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.impl.lobby.page.prebattle_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.page.prebattle_presenter.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.destroy (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.page.prebattle_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.prebattle_presenter.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setCurrentModeId (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getCurrentModeId (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.battleVehicle (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setQueueType (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setCurrentMode (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getBattleVehicleType (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getBattleStatus (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getCurrentMode (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getQueueType (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getStates (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getBattleButtonAlwaysOn (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.getStatesType (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setBattleStatus (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setBattleButtonAlwaysOn (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.PrebattleModel - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.PrebattleModel.setStates (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.page.prebattle_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.page.prebattle_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)