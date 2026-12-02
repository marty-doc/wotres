# gui.veh_post_progression.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.veh_post_progression.helpers
- **Objects:** 109
- **Updated:** 2026-12-02 11:17:44

## Objects

### gui.veh_post_progression.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_TYPES", 
    "AccountSettings", 
    "ExtendedMoney", 
    "GROUP_ID_BY_LAYOUT", 
    "LayoutIterator", 
    "TankSetupLayouts", 
    "VPP_ENTRY_POINT_LAST_SEEN_STEP", 
    "VehicleState", 
    "_LAYOUT_TO_INSTALLED", 
    "chain", 
    "getInstalledShells", 
    "getVehicleState", 
    "needToShowCounter", 
    "parseActionCompDescr", 
    "setDisabledSwitches", 
    "setFeatures", 
    "storeLastSeenStep", 
    "typing", 
    "updateInvInstalled"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.AccountSettings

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

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Progression and Economy

### gui.veh_post_progression.helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Progression and Economy

### gui.veh_post_progression.helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### gui.veh_post_progression.helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.veh_post_progression.helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.veh_post_progression.helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### gui.veh_post_progression.helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.veh_post_progression.helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.veh_post_progression.helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### gui.veh_post_progression.helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.helpers.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.ExtendedMoney"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.LayoutIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.LayoutIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.LayoutIterator"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.TankSetupLayouts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VPP_ENTRY_POINT_LAST_SEEN_STEP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehiclePostProgressionLastSeenStep

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.VehicleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** Progression and Economy, User Interface, Vehicles

### gui.veh_post_progression.helpers.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.helpers.VehicleState"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.chain"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.helpers.chain"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.getInstalledShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellsCDs, shellsLayout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface, Progression and Economy

### gui.veh_post_progression.helpers.getVehicleState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionCDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.helpers.needToShowCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### gui.veh_post_progression.helpers.parseActionCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.setDisabledSwitches

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state, groupIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.setFeatures

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state, actionCDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.helpers.storeLastSeenStep

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD, stepID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.veh_post_progression.helpers.updateInvInstalled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invData, setupsIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.veh_post_progression.helpers.TankSetupLayouts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.chain - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.chain.from_iterable (Runtime class dictionary)
- gui.veh_post_progression.helpers.chain - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.chain.next (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_PROPERTY** -> gui.veh_post_progression.helpers.VehicleState.features (Runtime property descriptor)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.addFeature (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.removePair (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.toActionCDs (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.removeUnlock (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.isEmpty (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.hasFeature (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.setPair (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.isUnlocked (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.toRawData (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.addUnlock (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_PROPERTY** -> gui.veh_post_progression.helpers.VehicleState.unlocks (Runtime property descriptor)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.getPair (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_PROPERTY** -> gui.veh_post_progression.helpers.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_PROPERTY** -> gui.veh_post_progression.helpers.VehicleState.pairs (Runtime property descriptor)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.removeFeature (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState.clean (Runtime class dictionary)
- gui.veh_post_progression.helpers.VehicleState - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.veh_post_progression.helpers.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.helpers.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.helpers.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.helpers.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.helpers.ExtendedMoney - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.helpers.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.helpers.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.helpers.ExtendedMoney - **DECLARES_PROPERTY** -> gui.veh_post_progression.helpers.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_post_progression.helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.convert (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.veh_post_progression.helpers.AccountSettings - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.veh_post_progression.helpers.LayoutIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.helpers.LayoutIterator - **DECLARES_METHOD** -> gui.veh_post_progression.helpers.LayoutIterator.next (Runtime class dictionary)