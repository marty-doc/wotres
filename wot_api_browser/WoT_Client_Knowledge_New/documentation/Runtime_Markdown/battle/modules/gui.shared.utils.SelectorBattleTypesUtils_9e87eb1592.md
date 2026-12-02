# gui.shared.utils.SelectorBattleTypesUtils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.shared.utils.SelectorBattleTypesUtils
- **Objects:** 62
- **Updated:** 2026-12-02 11:17:23

## Objects

### gui.shared.utils.SelectorBattleTypesUtils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/SelectorBattleTypesUtils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountSettings", 
    "KNOWN_SELECTOR_BATTLES", 
    "absolute_import", 
    "isKnownBattleType", 
    "setBattleTypeAsKnown", 
    "setBattleTypeAsUnknown"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings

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

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.utils.SelectorBattleTypesUtils.KNOWN_SELECTOR_BATTLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

knownSelectorBattles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.SelectorBattleTypesUtils.isKnownBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.SelectorBattleTypesUtils.setBattleTypeAsKnown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.SelectorBattleTypesUtils.setBattleTypeAsUnknown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.convert (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setSessionSettings (Runtime class dictionary)