# gui.impl.lobby.tank_setup.configurations.opt_device

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.configurations.opt_device
- **Objects:** 133
- **Updated:** 2026-12-02 11:13:26

## Objects

### gui.impl.lobby.tank_setup.configurations.opt_device

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/configurations/opt_device.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountSettings", 
    "BaseSelectedFilters", 
    "BaseTankSetupTabsController", 
    "Currency", 
    "DeluxeOptDeviceProvider", 
    "IItemsCache", 
    "ModernisedOptDeviceProvider", 
    "OptDeviceIntroductionController", 
    "OptDeviceSelectedFilters", 
    "OptDeviceTabs", 
    "OptDeviceTabsController", 
    "SHOW_OPT_DEVICE_HINT", 
    "SHOW_OPT_DEVICE_HINT_TROPHY", 
    "SHOW_OPT_MODERNIZED_DEVICE_HINT", 
    "SimpleOptDeviceProvider", 
    "SlotCategories", 
    "TrophyOptDeviceProvider", 
    "dependency", 
    "getOptDeviceTabByItem", 
    "operator", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings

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

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseSelectedFilters__filters", 
    "_addFilter", 
    "_clearFilters", 
    "_createSubFilterModel", 
    "_delFilter", 
    "_getFilteredItems", 
    "_selectedFilters", 
    "changeFilter", 
    "checkItem", 
    "clear", 
    "getItems", 
    "initFilters", 
    "resetFilters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._addFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._clearFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._createSubFilterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._delFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._getFilteredItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.checkItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.initFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.resetFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createViewModel", 
    "_getAllProviders", 
    "_providers", 
    "getProvider"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Modes and Scenarios, Entities and Components

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController.getProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.tank_setup.configurations.opt_device.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_lobbyCtx", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles, User Interface, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_sortItems", 
    "createSlot", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._sortItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DELUXE_INTRO", 
    "INTRO_BY_TAB", 
    "MODERNIZED_INTRO", 
    "SETTINGS", 
    "TROPHY_INTRO", 
    "getIntroduction", 
    "itemsCache", 
    "setIntroductionValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController.getIntroduction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabName, hasItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController.setIntroductionValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, introName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FIREPOWER", 
    "MOBILITY", 
    "STEALTH", 
    "SURVIVABILITY", 
    "_OptDeviceSelectedFilters__firepowerFilter", 
    "_OptDeviceSelectedFilters__mobilityFilter", 
    "_OptDeviceSelectedFilters__stealthFilter", 
    "_OptDeviceSelectedFilters__survivabilityFilter", 
    "changeFilter"
  ], 
  "bases": [
    "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__firepowerFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__mobilityFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__stealthFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__survivabilityFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED", 
    "SIMPLE", 
    "TROPHY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OptDeviceTabsController__updateSpecial", 
    "_getAllProviders", 
    "_updateDeluxe", 
    "_updateModernized", 
    "_updateSimple", 
    "_updateTrophy", 
    "getDefaultTab", 
    "getTabCurrency", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._OptDeviceTabsController__updateSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, tabName, isFirst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateDeluxe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateModernized

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateSimple

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateTrophy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.getTabCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.SHOW_OPT_DEVICE_HINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

showOptDeviceHint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.SHOW_OPT_DEVICE_HINT_TROPHY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

showOptDeviceHintTrophy

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.SHOW_OPT_MODERNIZED_DEVICE_HINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

showOptModernizedDeviceHint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_isInstallAllowed", 
    "_sortItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._isInstallAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._sortItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.getOptDeviceTabByItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.tank_setup.configurations.opt_device.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, XML and Game Configuration

## Relationships

- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters - **INHERITS** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters.changeFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__stealthFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__survivabilityFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__firepowerFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceSelectedFilters._OptDeviceSelectedFilters__mobilityFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.SimpleOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController - **INHERITS** -> gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.DeluxeOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.TrophyOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController.getIntroduction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceIntroductionController.setIntroductionValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.ModernisedOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.changeFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.checkItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.resetFilters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.getItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._clearFilters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._getFilteredItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._addFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.initFilters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._delFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters._createSubFilterModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.BaseSelectedFilters.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateModernized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateTrophy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateSimple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.getTabCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._updateDeluxe (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabsController._OptDeviceTabsController__updateSpecial (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.OptDeviceTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.Currency - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.Currency - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.Currency - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.configurations.opt_device.AccountSettings.setSessionSettings (Runtime class dictionary)