# gui.game_control.AOGAS

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.AOGAS
- **Objects:** 42
- **Updated:** 2026-12-02 11:05:06

## Objects

### gui.game_control.AOGAS

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/AOGAS.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "AOGASController", 
    "AOGAS_FORCE_START_NOTIFY", 
    "AOGAS_NOTIFY_MSG", 
    "AOGAS_NOTIFY_PERIOD", 
    "AOGAS_NOTIFY_TIME", 
    "AOGAS_TIME", 
    "AttributeEnumItem", 
    "BigWorld", 
    "Enumeration", 
    "Event", 
    "IAOGASController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "TIME_MODIFER", 
    "_AOGASNotificator", 
    "_DEFAULT_AOGAS_NOTIFY_TIMEOUT", 
    "absolute_import", 
    "division", 
    "round", 
    "time", 
    "time_utils", 
    "weakref"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.ACCOUNT_ATTR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.AOGASController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AOGASController__notifyAccount", 
    "_AOGASController__receiveAccOnline", 
    "_AOGASController__receiveAccountAttrs", 
    "_AOGASController__requestRequiredInfo", 
    "fini", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAOGASController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.AOGASController._AOGASController__notifyAccount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.AOGAS.AOGASController._AOGASController__receiveAccOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, accOnline)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.AOGASController._AOGASController__receiveAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.AOGASController._AOGASController__requestRequiredInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.AOGAS.AOGASController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.AOGASController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.AOGASController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.AOGASController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.AOGASController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AOGASController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.AOGAS_FORCE_START_NOTIFY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS.AOGAS_NOTIFY_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AOND_2_3", 
    "AOND_3_5", 
    "AOND_END", 
    "AOND_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS.AOGAS_NOTIFY_TIME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AOND_1", 
    "AOND_2", 
    "AOND_3", 
    "AOND_5"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS.AOGAS_TIME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "NO_GAIN", 
    "REDUCED_GAIN", 
    "RESET"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.AttributeEnumItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AttributeEnumItem__data", 
    "get"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.game_control.AOGAS.AttributeEnumItem.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.AttributeEnumItem"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.game_control.AOGAS.Enumeration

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

### gui.game_control.AOGAS.Enumeration._Enumeration__appendEnumItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, enumItem, instance, uniqueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.Enumeration"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.Enumeration._Enumeration__appendEnumItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enumList, instance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.Enumeration"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.Enumeration.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.Enumeration"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.Enumeration.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.Enumeration"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.Enumeration.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.Enumeration"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.Enumeration.lookup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.Enumeration"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.Enumeration.of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS.Enumeration"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.IAOGASController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onNotifyAccount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.AOGAS.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_control.AOGAS.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS.TIME_MODIFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS._AOGASNotificator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_AOGASNotificator__doNotify", 
    "_AOGASNotificator__getNextNotifyTime", 
    "_AOGASNotificator__getNotifyMessages", 
    "_AOGASNotificator__getNotifyPeriod", 
    "_AOGASNotificator__getPrevNotifyTime", 
    "_AOGASNotificator__notify", 
    "isStarted", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__doNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNextNotifyTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, AOND)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNotifyMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, AOND)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNotifyPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, AOND)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getPrevNotifyTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, AOND)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifyPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.AOGAS._AOGASNotificator.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS._AOGASNotificator.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, AOND)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS._AOGASNotificator.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator"
}

**Additional Topics:** User Interface

### gui.game_control.AOGAS._DEFAULT_AOGAS_NOTIFY_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5000.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.game_control.AOGAS.round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.AOGAS._AOGASNotificator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNotifyPeriod (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNotifyMessages (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNextNotifyTime (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__notify (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__doNotify (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator.isStarted (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator.stop (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator.start (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator - **DECLARES_METHOD** -> gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getPrevNotifyTime (Runtime class dictionary)
- gui.game_control.AOGAS - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.AOGAS - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.AOGAS.Enumeration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AOGAS.Enumeration - **DECLARES_METHOD** -> gui.game_control.AOGAS.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration - **DECLARES_METHOD** -> gui.game_control.AOGAS.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration - **DECLARES_METHOD** -> gui.game_control.AOGAS.Enumeration.keys (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration - **DECLARES_METHOD** -> gui.game_control.AOGAS.Enumeration.of (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration - **DECLARES_METHOD** -> gui.game_control.AOGAS.Enumeration.all (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration - **DECLARES_METHOD** -> gui.game_control.AOGAS.Enumeration.lookup (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration - **DECLARES_METHOD** -> gui.game_control.AOGAS.Enumeration.inject (Runtime class dictionary)
- gui.game_control.AOGAS.AOGAS_NOTIFY_PERIOD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AOGAS.AOGAS_NOTIFY_TIME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AOGAS - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.game_control.AOGAS.IAOGASController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AOGAS - **IMPORTS** -> time (Runtime module namespace reference)
- gui.game_control.AOGAS.AOGASController - **INHERITS** -> skeletons.gui.game_control.IAOGASController (Runtime class __bases__)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController._AOGASController__notifyAccount (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController._AOGASController__requestRequiredInfo (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController._AOGASController__receiveAccOnline (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController._AOGASController__receiveAccountAttrs (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController.fini (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController.onDisconnected (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController - **DECLARES_METHOD** -> gui.game_control.AOGAS.AOGASController.onLobbyInited (Runtime class dictionary)
- gui.game_control.AOGAS.AttributeEnumItem - **INHERITS** -> enumerations.EnumItem (Runtime class __bases__)
- gui.game_control.AOGAS.AttributeEnumItem - **DECLARES_METHOD** -> gui.game_control.AOGAS.AttributeEnumItem.get (Runtime class dictionary)
- gui.game_control.AOGAS - **IMPORTS** -> Event (Runtime module namespace reference)