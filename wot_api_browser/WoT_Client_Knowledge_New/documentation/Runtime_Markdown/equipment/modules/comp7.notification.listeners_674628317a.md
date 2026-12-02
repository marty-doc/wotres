# comp7.notification.listeners

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.notification.listeners
- **Objects:** 229
- **Updated:** 2026-12-02 10:58:29

## Objects

### comp7.notification.listeners

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/notification/listeners.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "BaseReminderListener", 
    "COMP7_BOND_EQUIPMENT_REMINDER_SHOWN_TIMESTAMP", 
    "COMP7_LAST_MASKOT_WITH_SEEN_REWARD", 
    "COMP7_LAST_SEASON_WITH_SEEN_REWARD", 
    "COMP7_MASKOT_ID", 
    "Comp7BondEquipmentDecorator", 
    "Comp7OfferTokenListener", 
    "Comp7RewardsSelectionView", 
    "IComp7Controller", 
    "IGuiLoader", 
    "MessageDecorator", 
    "NOTIFICATION_TYPE", 
    "Notifiable", 
    "NotificationData", 
    "NotificationPriorityLevel", 
    "R", 
    "SimpleNotifier", 
    "TokensRewardsView", 
    "ViewStatus", 
    "YearlyRewardsView", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "hasAvailableOfferTokens", 
    "partial", 
    "time_utils"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.AccountSettings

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

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, Resources and Configuration, Security and Validation

### comp7.notification.listeners.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Controls and Input, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.notification.listeners.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmpNotifications", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getNotificationId", 
    "_getNotificationType", 
    "_notify", 
    "_notifyOrRemove", 
    "_removeNotification"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener._cmpNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, new, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener._getNotificationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener._getNotificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener._notify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener._notifyOrRemove

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.BaseReminderListener._removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.COMP7_BOND_EQUIPMENT_REMINDER_SHOWN_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7BondEquipmentReminderShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.COMP7_LAST_MASKOT_WITH_SEEN_REWARD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LastMaskotWithSeenReward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.COMP7_LAST_SEASON_WITH_SEEN_REWARD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LastSeasonWithSeenReward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.COMP7_MASKOT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7BondEquipmentDecorator__comp7Controller", 
    "_Comp7BondEquipmentDecorator__getButtonState", 
    "_Comp7BondEquipmentDecorator__itemsCache", 
    "_Comp7BondEquipmentDecorator__onItemsSyncCompleted", 
    "_Comp7BondEquipmentDecorator__updateEntityButtons", 
    "_make", 
    "clear", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__getButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__onItemsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### comp7.notification.listeners.Comp7BondEquipmentDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7BondEquipmentDecorator.isShouldCountOnlyOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.Comp7OfferTokenListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Comp7OfferTokenListener__ENTITY_ID", 
    "_Comp7OfferTokenListener__TEMPLATE", 
    "_Comp7OfferTokenListener__TYPE", 
    "_Comp7OfferTokenListener__addNotifier", 
    "_Comp7OfferTokenListener__comp7Controller", 
    "_Comp7OfferTokenListener__getTimeToStart", 
    "_Comp7OfferTokenListener__guiLoader", 
    "_Comp7OfferTokenListener__noNoftifyRewardSelectionViews", 
    "_Comp7OfferTokenListener__noNoftifyRewardViews", 
    "_Comp7OfferTokenListener__noNotifyViewTypes", 
    "_Comp7OfferTokenListener__onComp7ConfigChanged", 
    "_Comp7OfferTokenListener__onTokensUpdate", 
    "_Comp7OfferTokenListener__onViewStatusChanged", 
    "_Comp7OfferTokenListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__addNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__getTimeToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startDate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onComp7ConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, priority, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7OfferTokenListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.Comp7RewardsSelectionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7RewardsSelectionView__getSelectedMetaTabId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDefaultTab", 
    "_getRewardType", 
    "_getTypesSortKey", 
    "_helper", 
    "_processReceivedRewards"
  ], 
  "bases": [
    "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.Comp7RewardsSelectionView._getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.Comp7RewardsSelectionView._getRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.Comp7RewardsSelectionView._getTypesSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.Comp7RewardsSelectionView._helper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.Comp7RewardsSelectionView._processReceivedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### comp7.notification.listeners.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.listeners.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.listeners.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.listeners.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Platform and System Integration

### comp7.notification.listeners.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.listeners.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.listeners.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.notification.listeners.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.notification.listeners.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.IGuiLoader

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

**Additional Topics:** Crew and Skills, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Localization and Text, Platform and System Integration

### comp7.notification.listeners.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Logging and Diagnostics, Social Features and Communication

### comp7.notification.listeners.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Platform and System Integration

### comp7.notification.listeners.MessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.MessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.MessageDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.MessageDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.MessageDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.MessageDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.MessageDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.MessageDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### comp7.notification.listeners.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.Notifiable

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.Notifiable"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

NotificationData(entityID, savedData, priorityLevel, entity)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new NotificationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new NotificationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationData.entity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationData.entityID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationData.priorityLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationData.savedData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.NotificationPriorityLevel"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, Resources and Configuration, Social Features and Communication

### comp7.notification.listeners.SimpleNotifier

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.SimpleNotifier"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_TokensRewardsView__isSelectableReward", 
    "_TokensRewardsView__onOpenNextScreen", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView._TokensRewardsView__isSelectableReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView._TokensRewardsView__onOpenNextScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView._getMainRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView._setProductsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.TokensRewardsView.willOpenRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.TokensRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_YearlyRewardsView__bonuses", 
    "_YearlyRewardsView__comp7Controller", 
    "_YearlyRewardsView__hasOfferReward", 
    "_YearlyRewardsView__hasYearlyVehicle", 
    "_YearlyRewardsView__itemsCache", 
    "_YearlyRewardsView__offersDataProvider", 
    "_YearlyRewardsView__onChangeType", 
    "_YearlyRewardsView__onOffersUpdated", 
    "_YearlyRewardsView__onOpenNextScreen", 
    "_YearlyRewardsView__onVideoStateChange", 
    "_YearlyRewardsView__onWindowAccessibilityChanged", 
    "_YearlyRewardsView__updateSeasonsResults", 
    "_YearlyRewardsView__updateYearlyVehicle", 
    "_YearlyRewardsView__willOpenRewardsSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "createToolTip", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onChangeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onVideoStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._getMainRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.YearlyRewardsView.willOpenRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### comp7.notification.listeners.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### comp7.notification.listeners.hasAvailableOfferTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### comp7.notification.listeners.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- comp7.notification.listeners.Comp7RewardsSelectionView - **INHERITS** -> gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase (Runtime class __bases__)
- comp7.notification.listeners.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7RewardsSelectionView._helper (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7RewardsSelectionView._processReceivedRewards (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7RewardsSelectionView._getDefaultTab (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7RewardsSelectionView._getRewardType (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7RewardsSelectionView._getTypesSortKey (Runtime class dictionary)
- comp7.notification.listeners.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.BaseReminderListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- comp7.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> comp7.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> comp7.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> comp7.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> comp7.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> comp7.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> comp7.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> comp7.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> comp7.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- comp7.notification.listeners.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7.notification.listeners.SimpleNotifier - **DECLARES_METHOD** -> comp7.notification.listeners.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7.notification.listeners.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.scale (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.formatters (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader - **DECLARES_METHOD** -> comp7.notification.listeners.IGuiLoader.fini (Runtime class dictionary)
- comp7.notification.listeners.IGuiLoader - **DECLARES_METHOD** -> comp7.notification.listeners.IGuiLoader.init (Runtime class dictionary)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader - **DECLARES_PROPERTY** -> comp7.notification.listeners.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.notification.listeners - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- comp7.notification.listeners.YearlyRewardsView - **INHERITS** -> comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._finalize (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOffersUpdated (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._onClose (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._packBonuses (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._getEvents (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._onLoading (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView.createToolTip (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onVideoStateChange (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onChangeType (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged (Runtime class dictionary)
- comp7.notification.listeners - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.notification.listeners.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setManualData (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._getValue (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setCounters (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.clearCache (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getCounters (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._readSection (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getFilter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.convert (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setFilter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getManualData (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings._setValue (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings - **DECLARES_METHOD** -> comp7.notification.listeners.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- comp7.notification.listeners.Comp7OfferTokenListener - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onTokensUpdate (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener.stop (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener._createDecorator (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__getTimeToStart (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__tryNotify (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__addNotifier (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onComp7ConfigChanged (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener.start (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener._createNotificationData (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onViewStatusChanged (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator.isPinned (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator._make (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator.getSavedData (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator.clear (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator.getType (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__onItemsSyncCompleted (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator.getGroup (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__getButtonState (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__updateEntityButtons (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **INHERITS** -> comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView._onLoading (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView._TokensRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView._setProductsData (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView._onClose (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView._packBonuses (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView._getEvents (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView - **DECLARES_METHOD** -> comp7.notification.listeners.TokensRewardsView._TokensRewardsView__isSelectableReward (Runtime class dictionary)
- comp7.notification.listeners - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.notification.listeners.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.Notifiable - **DECLARES_METHOD** -> comp7.notification.listeners.Notifiable.startNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable - **DECLARES_METHOD** -> comp7.notification.listeners.Notifiable.addNotificators (Runtime class dictionary)
- comp7.notification.listeners.Notifiable - **DECLARES_METHOD** -> comp7.notification.listeners.Notifiable.clearNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable - **DECLARES_METHOD** -> comp7.notification.listeners.Notifiable.stopNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable - **DECLARES_METHOD** -> comp7.notification.listeners.Notifiable.addNotificator (Runtime class dictionary)
- comp7.notification.listeners.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.notification.listeners.NotificationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> comp7.notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- comp7.notification.listeners.NotificationData - **DECLARES_METHOD** -> comp7.notification.listeners.NotificationData._make (Runtime class dictionary)
- comp7.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> comp7.notification.listeners.NotificationData.entity (Runtime property descriptor)
- comp7.notification.listeners.NotificationData - **DECLARES_METHOD** -> comp7.notification.listeners.NotificationData._replace (Runtime class dictionary)
- comp7.notification.listeners.NotificationData - **DECLARES_METHOD** -> comp7.notification.listeners.NotificationData._asdict (Runtime class dictionary)
- comp7.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> comp7.notification.listeners.NotificationData.savedData (Runtime property descriptor)
- comp7.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> comp7.notification.listeners.NotificationData.entityID (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.notification.listeners.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.subModes (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.rating (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.bans (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.isElite (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.progression (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_METHOD** -> comp7.notification.listeners.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller - **DECLARES_PROPERTY** -> comp7.notification.listeners.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.notification.listeners.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.NotificationPriorityLevel - **DECLARES_METHOD** -> comp7.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- comp7.notification.listeners.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.MessageDecorator._make (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.MessageDecorator.getSavedData (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.MessageDecorator.getType (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.MessageDecorator.update (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.MessageDecorator.getOrder (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator - **DECLARES_METHOD** -> comp7.notification.listeners.MessageDecorator.getGroup (Runtime class dictionary)
- comp7.notification.listeners - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)