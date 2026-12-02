# open_bundle.notification.listeners

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.notification.listeners
- **Objects:** 64
- **Updated:** 2026-12-02 11:22:23

## Objects

### open_bundle.notification.listeners

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/notification/listeners.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "GFNotificationTemplates", 
    "IOpenBundleController", 
    "ONE_DAY", 
    "OpenBundleListener", 
    "OpenBundleReminderDecorator", 
    "OpenBundleStartDecorator", 
    "TimeFormatter", 
    "_NotificationListener", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getCache", 
    "getServerUTCTime", 
    "getTextResource", 
    "isReminderNotificationShown", 
    "isStartNotificationShown", 
    "makeLocalServerTime", 
    "setReminderNotificationShown", 
    "uuid"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.GFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### open_bundle.notification.listeners.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### open_bundle.notification.listeners.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBundleListener__ENTITY_ID", 
    "_OpenBundleListener__onStatusChanged", 
    "_OpenBundleListener__openBundle", 
    "_OpenBundleListener__pushEventNotification", 
    "_OpenBundleListener__pushReminderNotification", 
    "_OpenBundleListener__pushStartNotification", 
    "_OpenBundleListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushEventNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushReminderNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushStartNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBundleReminderDecorator__ENTITY_ID", 
    "_OpenBundleReminderDecorator__makeEntity", 
    "_OpenBundleReminderDecorator__makeSettings", 
    "_OpenBundleReminderDecorator__openBundle", 
    "_OpenBundleReminderDecorator__update", 
    "_OpenBundleReminderDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, savedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### open_bundle.notification.listeners.OpenBundleReminderDecorator._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleReminderDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleReminderDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleStartDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenBundleStartDecorator__makeEntity", 
    "_OpenBundleStartDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleStartDecorator._OpenBundleStartDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleStartDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### open_bundle.notification.listeners.OpenBundleStartDecorator._OpenBundleStartDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleStartDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### open_bundle.notification.listeners.OpenBundleStartDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleStartDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.OpenBundleStartDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.OpenBundleStartDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners._NotificationListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners._NotificationListener.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners._NotificationListener"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Missions and Objectives, Social Features and Communication

### open_bundle.notification.listeners._NotificationListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners._NotificationListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners._NotificationListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.notification.listeners._NotificationListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Localization and Text, Resources and Configuration, Social Features and Communication

### open_bundle.notification.listeners.isReminderNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.isStartNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication, Store and Purchases

### open_bundle.notification.listeners.setReminderNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

## Relationships

- open_bundle.notification.listeners.OpenBundleReminderDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- open_bundle.notification.listeners.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleReminderDecorator._make (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleReminderDecorator.getSavedData (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__updateEntityButtons (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeSettings (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleReminderDecorator._getEvents (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeEntity (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__update (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- open_bundle.notification.listeners.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushEventNotification (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushStartNotification (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleListener.stop (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushReminderNotification (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__onStatusChanged (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleListener.start (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__tryNotify (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleStartDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- open_bundle.notification.listeners.OpenBundleStartDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleStartDecorator._OpenBundleStartDecorator__makeSettings (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleStartDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleStartDecorator._OpenBundleStartDecorator__makeEntity (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleStartDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleStartDecorator.getType (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleStartDecorator - **DECLARES_METHOD** -> open_bundle.notification.listeners.OpenBundleStartDecorator.getGroup (Runtime class dictionary)
- open_bundle.notification.listeners - **IMPORTS** -> uuid (Runtime module namespace reference)
- open_bundle.notification.listeners.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.notification.listeners - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.notification.listeners._NotificationListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.notification.listeners._NotificationListener - **DECLARES_METHOD** -> open_bundle.notification.listeners._NotificationListener.start (Runtime class dictionary)
- open_bundle.notification.listeners._NotificationListener - **DECLARES_METHOD** -> open_bundle.notification.listeners._NotificationListener.request (Runtime class dictionary)
- open_bundle.notification.listeners._NotificationListener - **DECLARES_METHOD** -> open_bundle.notification.listeners._NotificationListener.stop (Runtime class dictionary)
- open_bundle.notification.listeners - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- open_bundle.notification.listeners.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter - **DECLARES_METHOD** -> open_bundle.notification.listeners.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.notification.listeners.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.notification.listeners.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.notification.listeners.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.notification.listeners.IOpenBundleController.getBundle (Runtime class dictionary)