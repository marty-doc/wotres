# gui.easy_tank_equip.easy_tank_equip_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.easy_tank_equip.easy_tank_equip_helpers
- **Objects:** 65
- **Updated:** 2026-12-02 11:04:59

## Objects

### gui.easy_tank_equip.easy_tank_equip_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/easy_tank_equip/easy_tank_equip_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "EasyTankEquip", 
    "IEasyTankEquipController", 
    "dependency", 
    "getEasyTankEquipSetting", 
    "isAvailableForVehicle", 
    "setEasyTankEquipSetting", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Vehicles, Resources and Configuration, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Vehicles, Resources and Configuration, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Vehicles, Resources and Configuration, XML and Game Configuration

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.EasyTankEquip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CONSUMABLES_CARD_PRESET_SLOTS_ORDER", 
    "CONSUMABLES_CARD_SELECTED_PRESET_INDEX", 
    "EASY_TANK_EQUIP_SETTINGS", 
    "SHELLS_CARD_SELECTED_PRESET_INDEX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController"
}

**Additional Topics:** Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.getEasyTankEquipSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.easy_tank_equip.easy_tank_equip_helpers.isAvailableForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.easy_tank_equip.easy_tank_equip_helpers.setEasyTankEquipSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController - **DECLARES_PROPERTY** -> gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController.config (Runtime property descriptor)
- gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.EasyTankEquip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.easy_tank_equip.easy_tank_equip_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.easy_tank_equip.easy_tank_equip_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings - **DECLARES_METHOD** -> gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)