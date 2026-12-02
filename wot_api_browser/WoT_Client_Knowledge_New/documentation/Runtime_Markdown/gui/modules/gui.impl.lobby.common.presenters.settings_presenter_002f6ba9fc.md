# gui.impl.lobby.common.presenters.settings_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.common.presenters.settings_presenter
- **Objects:** 137
- **Updated:** 2026-12-02 11:11:10

## Objects

### gui.impl.lobby.common.presenters.settings_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/presenters/settings_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "SettingsModel", 
    "SettingsPresenter", 
    "ViewComponent", 
    "ViewModel", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "getmembers", 
    "logging", 
    "long", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getReadOnly", 
    "onUpdateSetting", 
    "setReadOnly"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsModel.getReadOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsModel.setReadOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SettingsPresenter__Any", 
    "_SettingsPresenter__fillModel", 
    "_SettingsPresenter__onAccountSettingsUpdated", 
    "_SettingsPresenter__onUpdateSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__Any

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsKey, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__onUpdateSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent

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

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.common.presenters.settings_presenter._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.getmembers

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.long"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.presenters.settings_presenter.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.long"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setReal (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getBool (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getMap (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getValue (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setArray (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setResource (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getArray (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setView (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel.rollback (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getView (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setMap (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setString (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getResource (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getString (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel.hold (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setBool (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel.transaction (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setValue (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getReal (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewModel.commit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.long - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.long.conjugate (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.long - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.long.bit_length (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.presenters.settings_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsModel.setReadOnly (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.common.presenters.settings_presenter.SettingsModel.getReadOnly (Runtime class dictionary)