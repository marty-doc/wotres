# fun_random.gui.feature.sub_systems.fun_notifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.sub_systems.fun_notifications
- **Objects:** 154
- **Updated:** 2026-12-02 10:59:26

## Objects

### fun_random.gui.feature.sub_systems.fun_notifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_notifications.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountSettings", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FunNewProgressionNotification", 
    "FunNewSubModesNotification", 
    "FunNotification", 
    "FunNotificationCtx", 
    "FunNotificationSubModeState", 
    "FunNotifications", 
    "FunStopSubModesNotification", 
    "FunSwitchOffSubModesNotification", 
    "FunSwitchOnSubModesNotification", 
    "FunTimersShifts", 
    "IFunRandomController", 
    "IGuiLoader", 
    "ISystemMessages", 
    "Notifiable", 
    "R", 
    "SCH_CLIENT_MSG_TYPE", 
    "SimpleNotifier", 
    "_NOTIFICATIONS_AGGREGATORS", 
    "_NOTIFICATIONS_BUILDERS", 
    "_defineSubModeState", 
    "_modeSelectorPredicate", 
    "absolute_import", 
    "dependency", 
    "ifNotificationsAllowed", 
    "ifNotificationsEnabled", 
    "skipNoSubModesAction", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings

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

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.FUN_RANDOM_NOTIFICATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funRandomNotifications

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildNotifications"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_NEW_NOTIFICATION", 
    "_NEW_STATES", 
    "_PROGRESSION_NOTIFICATION", 
    "aggregateNotifications", 
    "buildNotifications", 
    "isNewProgression", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification.aggregateNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getSettingsKeys", 
    "_isNewProgression", 
    "_markProgressionAsSeen", 
    "aggregateNotifications", 
    "buildNotifications", 
    "notificationType", 
    "updateStoredSubModes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._getSettingsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModes, subModesIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._isNewProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._markProgressionAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progression, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.aggregateNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.updateStoredSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isInFunRandom", 
    "newStates", 
    "progression", 
    "settings", 
    "subModes", 
    "transactions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationSubModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationSubModeState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationSubModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications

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

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__clearNotificationsQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__defineSubModesStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__getNotificationsTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__isModeSelectorOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__processNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** Platform and System Integration, User Interface, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__processNotificationsQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** Platform and System Integration, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__pushNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (notifications, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.addToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.isNotificationsAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.isNotificationsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.markSeenAsFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (controller, subModesToAction, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.pushNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (notifications, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.startNotificationPushing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.stopNotificationPushing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FINISH_STATES", 
    "_PROGRESSION_NOTIFICATION", 
    "_STOP_NOTIFICATIONS", 
    "aggregateNotifications", 
    "buildNotifications", 
    "isNewProgression", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification.aggregateNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, notifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AVAILABLE_STATE", 
    "_FROZEN_STATE", 
    "buildNotifications", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AVAILABLE_STATE", 
    "buildNotifications", 
    "subModesIDs"
  ], 
  "bases": [
    "fun_random.gui.feature.models.notifications.FunNotification"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification.buildNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.FunTimersShifts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "NOTIFICATIONS", 
    "PROGRESSION", 
    "SUB_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Logging and Diagnostics, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader"
}

**Additional Topics:** User Interface, Platform and System Integration, Crew and Skills, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_notifications.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications._defineSubModeState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subMode, now)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications._modeSelectorPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (view)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.ifNotificationsAllowed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (useQueue=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.ifNotificationsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_notifications.skipNoSubModesAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

## Relationships

- fun_random.gui.feature.sub_systems.fun_notifications.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNewProgressionNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationSubModeState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationSubModeState - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationSubModeState._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOnSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunStopSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.proto (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.pushMessage (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNewSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.entitiesFactory (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.scale (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.resourceManager (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.uiLogger (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.formatters (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.layoutManager (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.windowsManager (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.systemLocale (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IGuiLoader.tutorial (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.updateStoredSubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._markProgressionAsSeen (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.aggregateNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._getSettingsKeys (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotification._isNewProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **INHERITS** -> skeletons.gui.game_control.IFunNotifications (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.startNotificationPushing (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__processNotificationsQueue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.isNotificationsEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.stopNotificationPushing (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__getNotificationsTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.pushNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__clearNotificationsQueue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__defineSubModesStates (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.addToQueue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.isNotificationsAllowed (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__isModeSelectorOpen (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications.markSeenAsFrozen (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__processNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunNotifications._FunNotifications__pushNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification - **INHERITS** -> fun_random.gui.feature.models.notifications.FunNotification (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.FunSwitchOffSubModesNotification.buildNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.FunNotificationCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.addNotificators (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.Notifiable.addNotificator (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.onSettingsChanging (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_notifications.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_notifications - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_notifications.FunTimersShifts - **INHERITS** -> __builtin__.object (Runtime class __bases__)