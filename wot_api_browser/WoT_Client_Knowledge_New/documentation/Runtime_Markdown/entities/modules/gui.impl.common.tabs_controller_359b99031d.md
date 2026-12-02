# gui.impl.common.tabs_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.impl.common.tabs_controller
- **Objects:** 72
- **Updated:** 2026-12-02 11:06:12

## Objects

### gui.impl.common.tabs_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/tabs_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountSettings", 
    "OPT_DEVICE_TAB_VISITED", 
    "TabsController", 
    "absolute_import", 
    "inspect", 
    "iterkeys", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.common.tabs_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.tabs_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.tabs_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.tabs_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.common.tabs_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.common.tabs_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.common.tabs_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.tabs_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.impl.common.tabs_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.tabs_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.tabs_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.tabs_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.common.tabs_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.common.tabs_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.common.tabs_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.tabs_controller.OPT_DEVICE_TAB_VISITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

optDeviceTabVisited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_autoCreating", 
    "_createViewModel", 
    "_getTabs", 
    "_tabs", 
    "createTabModels", 
    "getDefaultTab", 
    "isVisited", 
    "setVisited", 
    "tabOrderKey", 
    "tabs", 
    "updateTabModel", 
    "updateTabModels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.tabs_controller.TabsController._getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController.createTabModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabsArray, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController.isVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController.setVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController.updateTabModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName, tabsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.TabsController.updateTabModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.tabs_controller.TabsController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.iterkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.tabs_controller.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.common.tabs_controller.TabsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController._createViewModel (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_PROPERTY** -> gui.impl.common.tabs_controller.TabsController.tabs (Runtime property descriptor)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController.createTabModels (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController.setVisited (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController.updateTabModel (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController.updateTabModels (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController._getTabs (Runtime class dictionary)
- gui.impl.common.tabs_controller.TabsController - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.TabsController.isVisited (Runtime class dictionary)
- gui.impl.common.tabs_controller - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.impl.common.tabs_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.convert (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.common.tabs_controller.AccountSettings - **DECLARES_METHOD** -> gui.impl.common.tabs_controller.AccountSettings.setSessionSettings (Runtime class dictionary)