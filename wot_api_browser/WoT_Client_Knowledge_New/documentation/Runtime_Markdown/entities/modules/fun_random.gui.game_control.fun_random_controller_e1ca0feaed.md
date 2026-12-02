# fun_random.gui.game_control.fun_random_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/fun_random.gui.game_control.fun_random_controller
- **Objects:** 256
- **Updated:** 2026-12-02 10:59:28

## Objects

### fun_random.gui.game_control.fun_random_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/game_control/fun_random_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AccountSettings", 
    "DEFAULT_SETTINGS_KEY", 
    "FUNCTIONAL_FLAG", 
    "FUN_EVENT_ID_KEY", 
    "FUN_GAME_PARAMS_KEY", 
    "FUN_RANDOM_LAST_PRESET", 
    "FunHiddenVehicles", 
    "FunModeConfigurationProvider", 
    "FunNotifications", 
    "FunProgressions", 
    "FunRandomConfig", 
    "FunRandomController", 
    "FunSubModesHolder", 
    "FunSubModesInfo", 
    "FunSubscription", 
    "IFunRandomController", 
    "IGlobalListener", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "isOnlyFunRandomVehicle", 
    "notifyCaller", 
    "setBattleTypeAsUnknown", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.AccountSettings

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

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### fun_random.gui.game_control.fun_random_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### fun_random.gui.game_control.fun_random_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### fun_random.gui.game_control.fun_random_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.DEFAULT_SETTINGS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FUN_EVENT_ID_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funEventID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FUN_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

fun_random_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FUN_RANDOM_LAST_PRESET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomLastPreset

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles._FunHiddenVehicles__onSelectVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.startVehiclesListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.stopVehiclesListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.updateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, desiredSubMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_UNDEFINED_ASSETS_PACK_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationModel"
  ], 
  "bases": [
    "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider._getRuntimeConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunNotifications

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_FunNotifications__clearNotificationsQueue", 
    "_FunNotifications__defineSubModesStates", 
    "_FunNotifications__getNotificationsTimer", 
    "_FunNotifications__gui", 
    "_FunNotifications__isModeSelectorOpen", 
    "_FunNotifications__processNotifications", 
    "_FunNotifications__processNotificationsQueue", 
    "_FunNotifications__pushNotification", 
    "_FunNotifications__systemMessages", 
    "addToQueue", 
    "clear", 
    "fini", 
    "isNotificationsAllowed", 
    "isNotificationsEnabled", 
    "markSeenAsFrozen", 
    "pushNotification", 
    "startNotificationPushing", 
    "stopNotificationPushing", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunNotifications", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__clearNotificationsQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__defineSubModesStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__getNotificationsTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__isModeSelectorOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__processNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__processNotificationsQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Platform and System Integration

### fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__pushNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (notifications, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.addToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.isNotificationsAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.isNotificationsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.markSeenAsFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.pushNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (notifications, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.startNotificationPushing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.stopNotificationPushing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunNotifications.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunNotifications"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunProgressions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunProgressions__buildActiveProgression", 
    "_FunProgressions__buildProgression", 
    "_FunProgressions__eventsCache", 
    "_FunProgressions__invalidateProgressions", 
    "_FunProgressions__invokeProgressionEvent", 
    "_FunProgressions__itemsCache", 
    "_FunProgressions__onEventsSyncCompleted", 
    "_FunProgressions__onProgressionTick", 
    "_FunProgressions__onProgressionUpdate", 
    "_FunProgressions__onTokensUpdate", 
    "_FunProgressions__recalculateProgressionTimer", 
    "clear", 
    "fini", 
    "getActiveProgression", 
    "getProgressionTimer", 
    "getSettings", 
    "isProgressionExecutor", 
    "startProgressListening", 
    "stopProgressListening", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunProgressions", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__buildActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__buildProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pConfig, isFirst, isLast, quests, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__invalidateProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Security and Validation

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__invokeProgressionEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onEventsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onProgressionTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onProgressionUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__recalculateProgressionTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests, newProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### fun_random.gui.game_control.fun_random_controller.FunProgressions.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions.getProgressionTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### fun_random.gui.game_control.fun_random_controller.FunProgressions.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunProgressions.isProgressionExecutor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions.startProgressListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions.stopProgressListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunProgressions.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunProgressions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunRandomConfig__filterAllowedFields", 
    "_FunRandomConfig__packMetaProgressionConfig", 
    "_FunRandomConfig__packSubModesConfigs", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunRandomConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__filterAllowedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, allowedFields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__packMetaProgressionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__packSubModesConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_FunRandomController__clearListening", 
    "_FunRandomController__createFunConfigurationProvider", 
    "_FunRandomController__doSelectPrbAction", 
    "_FunRandomController__getSubSystems", 
    "_FunRandomController__lobbyContext", 
    "_FunRandomController__onServerSettingsChanged", 
    "_FunRandomController__onServerSettingsUpdate", 
    "_FunRandomController__storeFunRandomPreset", 
    "_FunRandomController__updateFunRandomSettings", 
    "fini", 
    "getAssetsPointer", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunRandomController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__clearListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__createFunConfigurationProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__doSelectPrbAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__getSubSystems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__onServerSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__storeFunRandomPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__updateFunRandomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevSettings, newSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.getAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.FunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.FunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.FunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.FunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunSubModesHolder__createSubModes", 
    "_FunSubModesHolder__destroySubModes", 
    "_FunSubModesHolder__invalidateSubModes", 
    "_FunSubModesHolder__invokeSubModesEvent", 
    "_FunSubModesHolder__invokeSubModesMethod", 
    "_FunSubModesHolder__onSubModeEvent", 
    "_FunSubModesHolder__setDesiredSubMode", 
    "clear", 
    "fini", 
    "getBattleSubMode", 
    "getBattleSubModeID", 
    "getDesiredSubMode", 
    "getDesiredSubModeID", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesIDs", 
    "setDesiredSubModeID", 
    "startNotification", 
    "stopNotification", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubModesHolder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__createSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__destroySubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invalidateSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Security and Validation

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invokeSubModesEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invokeSubModesMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__onSubModeEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__setDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getBattleSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubModesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevSettings, newSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesHolder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "fini", 
    "getEventEndDate", 
    "getLeftTimeToPrimeTimesEnd", 
    "getPerformanceAlertGroup", 
    "getPrimeTimesForDay", 
    "getSubModesStatus", 
    "getTimeLeftUntilCycleSequenceFinish", 
    "isAvailable", 
    "isEntryPointAvailable"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubModesInfo"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getEventEndDate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getPerformanceAlertGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getTimeLeftUntilCycleSequenceFinish

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubModesInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FunSubscription__addSubModesListener", 
    "addListener", 
    "clear", 
    "fini", 
    "handleEvent", 
    "removeListener", 
    "resume", 
    "startCoreNotifications", 
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubscription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription._FunSubscription__addSubModesListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription.handleEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.FunSubscription.startCoreNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.FunSubscription.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.FunSubscription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController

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

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IFunRandomController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.PrbAction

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

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### fun_random.gui.game_control.fun_random_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.game_control.fun_random_controller.isOnlyFunRandomVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.game_control.fun_random_controller.notifyCaller

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.game_control.fun_random_controller.setBattleTypeAsUnknown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **INHERITS** -> skeletons.gui.game_control.IFunRandomController (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__createFunConfigurationProvider (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__getSubSystems (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.onAvatarBecomePlayer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__doSelectPrbAction (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__onServerSettingsChanged (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__updateFunRandomSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.onAccountBecomeNonPlayer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.onDisconnected (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__clearListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.onLobbyInited (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__storeFunRandomPreset (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController._FunRandomController__onServerSettingsUpdate (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomController - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomController.onLobbyStarted (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **INHERITS** -> skeletons.gui.game_control.IFunSubModesInfo (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getPrimeTimesForDay (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getEventEndDate (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.isAvailable (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getTimeLeftUntilCycleSequenceFinish (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesInfo - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesInfo.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.IGlobalListener - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **INHERITS** -> skeletons.gui.game_control.IFunSubscription (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription.addListener (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription.suspend (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription.resume (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription.handleEvent (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription.startCoreNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription._FunSubscription__addSubModesListener (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubscription - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubscription.removeListener (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig - **INHERITS** -> fun_random.helpers.server_settings._FunRandomConfig (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__packMetaProgressionConfig (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomConfig.replace (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__filterAllowedFields (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomConfig.defaults (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunRandomConfig - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunRandomConfig._FunRandomConfig__packSubModesConfigs (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **INHERITS** -> skeletons.gui.game_control.IFunProgressions (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.getProgressionTimer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onProgressionTick (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.startProgressListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.getActiveProgression (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.getSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__invalidateProgressions (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onTokensUpdate (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__invokeProgressionEvent (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__recalculateProgressionTimer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.isProgressionExecutor (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.stopProgressListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions.updateSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__buildProgression (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__buildActiveProgression (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onProgressionUpdate (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunProgressions._FunProgressions__onEventsSyncCompleted (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **INHERITS** -> skeletons.gui.game_control.IFunNotifications (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.startNotificationPushing (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__processNotificationsQueue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.isNotificationsEnabled (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.stopNotificationPushing (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__getNotificationsTimer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.pushNotification (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.updateSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__clearNotificationsQueue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__defineSubModesStates (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.addToQueue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.isNotificationsAllowed (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__isModeSelectorOpen (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications.markSeenAsFrozen (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__processNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunNotifications._FunNotifications__pushNotification (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles - **INHERITS** -> skeletons.gui.game_control.IFunHiddenVehicles (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.startVehiclesListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles._FunHiddenVehicles__onSelectVehicleInHangar (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.updateCurrentVehicle (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunHiddenVehicles.stopVehiclesListening (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **INHERITS** -> skeletons.gui.game_control.IFunSubModesHolder (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.startNotification (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__destroySubModes (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getBattleSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.stopNotification (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.fini (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__setDesiredSubMode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invokeSubModesMethod (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invalidateSubModes (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__onSubModeEvent (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubModesIDs (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubModes (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getSubMode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__invokeSubModesEvent (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder._FunSubModesHolder__createSubModes (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunSubModesHolder - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunSubModesHolder.updateSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider - **INHERITS** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.FunModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.update (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.clear (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_PROPERTY** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- fun_random.gui.game_control.fun_random_controller.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.game_control.fun_random_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)