# MemoryCriticalController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/MemoryCriticalController
- **Objects:** 39
- **Updated:** 2026-12-02 10:57:00

## Objects

### MemoryCriticalController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/MemoryCriticalController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "IGameSessionController", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_NOTE", 
    "MemoryCriticalController", 
    "MemoryCriticalLogger", 
    "absolute_import", 
    "dependency", 
    "g_critMemHandler", 
    "partial"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### MemoryCriticalController.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### MemoryCriticalController.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### MemoryCriticalController.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ORIGIN_DEFAULT", 
    "_MemoryCriticalController__checkStep", 
    "_MemoryCriticalController__getLoweredOption", 
    "_MemoryCriticalController__getLoweredOptionLabel", 
    "_MemoryCriticalController__setGraphicsSetting", 
    "cleanupCheck", 
    "destroy", 
    "gameSession", 
    "initializeLogger", 
    "messages", 
    "restore", 
    "startSelfcheck"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__checkStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blockSize, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__getLoweredOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__getLoweredOptionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__setGraphicsSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Graphics and Rendering

### MemoryCriticalController.MemoryCriticalController.cleanupCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalController.initializeLogger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### MemoryCriticalController.MemoryCriticalController.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalController.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### MemoryCriticalController.MemoryCriticalController.startSelfcheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### MemoryCriticalController.MemoryCriticalLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "initialize", 
    "log"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### MemoryCriticalController.MemoryCriticalLogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalLogger"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### MemoryCriticalController.MemoryCriticalLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MemoryCriticalController.MemoryCriticalLogger"
}

**Additional Topics:** Logging and Diagnostics, Client-Server Communication, Entities and Components, Equipment and Consumables

### MemoryCriticalController.g_critMemHandler

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### MemoryCriticalController.partial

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

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- MemoryCriticalController.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- MemoryCriticalController.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.sessionDuration (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_METHOD** -> MemoryCriticalController.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_METHOD** -> MemoryCriticalController.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController - **DECLARES_METHOD** -> MemoryCriticalController.IGameSessionController.getKickAtTime (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController - **DECLARES_METHOD** -> MemoryCriticalController.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController - **DECLARES_METHOD** -> MemoryCriticalController.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.isParentControlActive (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_METHOD** -> MemoryCriticalController.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.battlesCount (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.lastBanMsg (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_METHOD** -> MemoryCriticalController.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController - **DECLARES_PROPERTY** -> MemoryCriticalController.IGameSessionController.isAdult (Runtime property descriptor)
- MemoryCriticalController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- MemoryCriticalController.MemoryCriticalController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController.cleanupCheck (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController.restore (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__setGraphicsSetting (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__checkStep (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_PROPERTY** -> MemoryCriticalController.MemoryCriticalController.messages (Runtime property descriptor)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController.initializeLogger (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController.startSelfcheck (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__getLoweredOptionLabel (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController.destroy (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__getLoweredOption (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- MemoryCriticalController.MemoryCriticalLogger - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalLogger.log (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalLogger - **DECLARES_METHOD** -> MemoryCriticalController.MemoryCriticalLogger.initialize (Runtime class dictionary)
- MemoryCriticalController - **IMPORTS** -> Event (Runtime module namespace reference)
- MemoryCriticalController - **IMPORTS** -> BigWorld (Runtime module namespace reference)