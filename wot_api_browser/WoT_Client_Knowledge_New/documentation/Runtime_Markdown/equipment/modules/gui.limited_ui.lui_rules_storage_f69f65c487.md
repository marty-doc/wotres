# gui.limited_ui.lui_rules_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.limited_ui.lui_rules_storage
- **Objects:** 143
- **Updated:** 2026-12-02 11:14:23

## Objects

### gui.limited_ui.lui_rules_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/limited_ui/lui_rules_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "EnumItem", 
    "Enumeration", 
    "ISettingsCore", 
    "LUI_RULES", 
    "LuiRuleTypes", 
    "RulesStorageMaker", 
    "SequenceIDGenerator", 
    "_LimitedUIRule", 
    "_LimitedUIRules", 
    "_POSTPONED_RULES_DELAY", 
    "_SERVER_SETTINGS_BLOCK_BITS", 
    "_logger", 
    "defaultdict", 
    "dependency", 
    "listitems", 
    "logging", 
    "namedtuple", 
    "parseExpression", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.limited_ui.lui_rules_storage.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.limited_ui.lui_rules_storage.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.limited_ui.lui_rules_storage.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.EnumItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EnumItem__index", 
    "_EnumItem__name", 
    "index", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.EnumItem.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.EnumItem"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.EnumItem.name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.EnumItem"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.Enumeration

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<member '__doc__' of 'Enumeration' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.Enumeration._Enumeration__appendEnumItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, enumItem, instance, uniqueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.Enumeration._Enumeration__appendEnumItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enumList, instance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.Enumeration.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.Enumeration.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.Enumeration.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.Enumeration.lookup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.Enumeration.of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.Enumeration"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage.LuiRuleTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "NOVICE", 
    "PERMANENT", 
    "VERSIONED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.RulesStorageMaker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_RulesStorageMaker__makeRuleData", 
    "_RulesStorageMaker__makeRules", 
    "_RulesStorageMaker__makeRulesData", 
    "_RulesStorageMaker__normalizeRuleItem", 
    "makeStorage", 
    "updateStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRuleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idGen, expressionStr, message, ruleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rawRulesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRulesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleType, rules, idGen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__normalizeRuleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, rulesIDs, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.RulesStorageMaker.makeStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.RulesStorageMaker.updateStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, storage, rawRulesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.RulesStorageMaker"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_rules_storage.SequenceIDGenerator"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.limited_ui.lui_rules_storage._LimitedUIRule"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_LimitedUIRules__clearStoredVersionedRules", 
    "_LimitedUIRules__getServerRuleStorageInfo", 
    "_LimitedUIRules__hasPostponedRules", 
    "_LimitedUIRules__isClientRuleCompleted", 
    "_LimitedUIRules__isServerRuleCompleted", 
    "_LimitedUIRules__settingsCore", 
    "_LimitedUIRules__storePostponedRulesByDelay", 
    "clear", 
    "clearPostponedRulesCallback", 
    "completeRule", 
    "completeRules", 
    "getRule", 
    "getRulesIDs", 
    "getRulesIDsByTypes", 
    "getSysMessage", 
    "getTokens", 
    "hasRule", 
    "hasRules", 
    "hasRulesByTypes", 
    "isCompleted", 
    "storePostponedRules", 
    "updateRules"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__clearStoredVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__getServerRuleStorageInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rule)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__hasPostponedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__isClientRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__isServerRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rule)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__storePostponedRulesByDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface, Store and Purchases, Timers and Scheduling

### gui.limited_ui.lui_rules_storage._LimitedUIRules.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.clearPostponedRulesCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.completeRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getRulesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getRulesIDsByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._LimitedUIRules.storePostponedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.limited_ui.lui_rules_storage._LimitedUIRules.updateRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage._LimitedUIRules"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage._POSTPONED_RULES_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.limited_ui.lui_rules_storage._SERVER_SETTINGS_BLOCK_BITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.limited_ui.lui_rules_storage._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.limited_ui.lui_rules_storage.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.limited_ui.lui_rules_storage.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.limited_ui.lui_rules_storage.defaultdict"
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.limited_ui.lui_rules_storage.parseExpression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (condition)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.limited_ui.lui_rules_storage.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.defaultdict - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.defaultdict.copy (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.EnumItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.EnumItem - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.EnumItem.index (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.EnumItem - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.EnumItem.name (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.isCompleted (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.getRule (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.getRulesIDsByTypes (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRulesByTypes (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.completeRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__isServerRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.getSysMessage (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__storePostponedRulesByDelay (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.getTokens (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__isClientRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.hasRule (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.getRulesIDs (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.updateRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__clearStoredVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.completeRule (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.clear (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__getServerRuleStorageInfo (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.storePostponedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules._LimitedUIRules__hasPostponedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage._LimitedUIRules - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage._LimitedUIRules.clearPostponedRulesCallback (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.limited_ui.lui_rules_storage.Enumeration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.Enumeration - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.Enumeration.keys (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.Enumeration.of (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.Enumeration.all (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.Enumeration.lookup (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.Enumeration - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.Enumeration.inject (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.LuiRuleTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.limited_ui.lui_rules_storage.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.SequenceIDGenerator.max (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.SequenceIDGenerator.next (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.limited_ui.lui_rules_storage.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_rules_storage.ISettingsCore.isReady (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.applySetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.fini (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_rules_storage.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.packSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.clear (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_rules_storage.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.init (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.getSetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_rules_storage.ISettingsCore.storages (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_PROPERTY** -> gui.limited_ui.lui_rules_storage.ISettingsCore.options (Runtime property descriptor)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.applySettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.ISettingsCore - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__normalizeRuleItem (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.RulesStorageMaker.updateStorage (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRuleData (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.RulesStorageMaker.makeStorage (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.RulesStorageMaker - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.RulesStorageMaker._RulesStorageMaker__makeRulesData (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.CONST_CONTAINER - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.limited_ui.lui_rules_storage._LimitedUIRule - **INHERITS** -> gui.limited_ui.lui_rules_storage._LimitedUIRule (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getNotifications (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setManualData (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._getValue (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setCounters (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getFavorites (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.clearCache (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getCounters (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setNotifications (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._readSection (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._readUserSection (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getFilter (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.rebindKey (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.convert (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setFavorites (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setFilter (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getManualData (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings._setValue (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage.AccountSettings - **DECLARES_METHOD** -> gui.limited_ui.lui_rules_storage.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.limited_ui.lui_rules_storage - **IMPORTS** -> BigWorld (Runtime module namespace reference)