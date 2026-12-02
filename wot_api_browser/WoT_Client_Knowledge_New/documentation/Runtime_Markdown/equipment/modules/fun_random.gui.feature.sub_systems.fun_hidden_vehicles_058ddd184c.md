# fun_random.gui.feature.sub_systems.fun_hidden_vehicles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.sub_systems.fun_hidden_vehicles
- **Objects:** 109
- **Updated:** 2026-12-02 10:59:25

## Objects

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_hidden_vehicles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "CURRENT_VEHICLE", 
    "EVENT_BUS_SCOPE", 
    "FunHiddenVehicles", 
    "IFunRandomController", 
    "IItemsCache", 
    "IPrbListener", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "first", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getVehicleComparisonKey", 
    "isOnlyFunRandomVehicle", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings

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

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.CURRENT_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

current

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunHiddenVehicles__itemsCache", 
    "_FunHiddenVehicles__onSelectVehicleInHangar", 
    "fini", 
    "startVehiclesListening", 
    "stopVehiclesListening", 
    "updateCurrentVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunHiddenVehicles", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles._FunHiddenVehicles__onSelectVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.startVehiclesListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.stopVehiclesListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.updateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, desiredSubMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PrbAction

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, User Interface, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.g_currentVehicle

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

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.getVehicleComparisonKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.isOnlyFunRandomVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### fun_random.gui.feature.sub_systems.fun_hidden_vehicles.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

## Relationships

- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.stopPrbListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.prbEntity (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.prbDispatcher (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IPrbListener.startPrbListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles - **INHERITS** -> skeletons.gui.game_control.IFunHiddenVehicles (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.startVehiclesListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles._FunHiddenVehicles__onSelectVehicleInHangar (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.updateCurrentVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.FunHiddenVehicles.stopVehiclesListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.onSettingsChanging (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_hidden_vehicles.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- fun_random.gui.feature.sub_systems.fun_hidden_vehicles - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)