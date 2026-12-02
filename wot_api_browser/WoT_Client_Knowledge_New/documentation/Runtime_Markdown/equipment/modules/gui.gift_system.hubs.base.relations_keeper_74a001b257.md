# gui.gift_system.hubs.base.relations_keeper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.base.relations_keeper
- **Objects:** 60
- **Updated:** 2026-12-02 11:05:49

## Objects

### gui.gift_system.hubs.base.relations_keeper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/base/relations_keeper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseMessegesDelayer", 
    "GiftEventBaseKeeper", 
    "GiftMessageType", 
    "GifterResponseState", 
    "IGiftEventKeeper", 
    "Notifiable", 
    "SimpleNotifier", 
    "_DEFAULT_SEND_LIMIT", 
    "_ENDLESS_INTERVAL", 
    "defaultdict", 
    "getCurrentTimestamp", 
    "ifMessagesAllowed", 
    "ifMessagesEnabled", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_clearMessagesQueue", 
    "_msgHandlers", 
    "_msgQueue", 
    "_processMessagesQueue", 
    "addToQueue", 
    "destroy", 
    "isMessagesEnabled", 
    "isMessagesSuspended"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer._clearMessagesQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer._processMessagesQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer"
}

**Additional Topics:** Platform and System Integration, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.addToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, msgData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_GiftEventBaseKeeper__clearAllRelations", 
    "_GiftEventBaseKeeper__clearCallback", 
    "_GiftEventBaseKeeper__currentTimeInterval", 
    "_GiftEventBaseKeeper__expireDelta", 
    "_GiftEventBaseKeeper__expireTime", 
    "_GiftEventBaseKeeper__getTimestampInterval", 
    "_GiftEventBaseKeeper__incomeRelations", 
    "_GiftEventBaseKeeper__isCurrentTimestamp", 
    "_GiftEventBaseKeeper__outcomeRelations", 
    "_GiftEventBaseKeeper__sendLimit", 
    "_GiftEventBaseKeeper__updateCurrentTimeInterval", 
    "_GiftEventBaseKeeper__updateExpiredRelations", 
    "_processIncomeMessage", 
    "_processOutcomeMessage", 
    "_processWebState", 
    "destroy", 
    "getClearingDelta", 
    "getExpirationDelta", 
    "getIncomeRelations", 
    "getOutcomeRelations", 
    "getSendLimit", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "processIncomeMessage", 
    "processOutcomeMessage", 
    "processWebState", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getClearingDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getExpirationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getIncomeRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getOutcomeRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getSendLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.base.relations_keeper.GiftMessageType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "HISTORY", 
    "INCOME", 
    "LIMITS", 
    "OUTCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GiftMessageType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftMessageType"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GifterResponseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_DISCONNECTED", 
    "REQUESTS_DISABLED", 
    "REQUEST_IN_PROGRESS", 
    "WEB_FAILURE", 
    "WEB_SUCCESS", 
    "WGCG_NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.GifterResponseState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GifterResponseState"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getClearingDelta", 
    "getExpirationDelta", 
    "getIncomeRelations", 
    "getOutcomeRelations", 
    "getSendLimit", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "processIncomeMessage", 
    "processOutcomeMessage", 
    "processWebState"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getClearingDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getExpirationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getIncomeRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getOutcomeRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getSendLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outcomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.base.relations_keeper.Notifiable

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.relations_keeper.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.relations_keeper.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.relations_keeper.SimpleNotifier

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.SimpleNotifier"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.relations_keeper._DEFAULT_SEND_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper._ENDLESS_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.defaultdict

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

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.defaultdict"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.getCurrentTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.ifMessagesAllowed

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.base.relations_keeper.ifMessagesEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.gift_system.hubs.base.relations_keeper.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.defaultdict - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.defaultdict.copy (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftMessageType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.GiftMessageType - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftMessageType._member_type_ (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **INHERITS** -> gui.gift_system.hubs.subsystems.BaseMessegesDelayer (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getClearingDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getExpirationDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getSendLimit (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getOutcomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getIncomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.SimpleNotifier - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GifterResponseState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.GifterResponseState - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GifterResponseState._member_type_ (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.Notifiable - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.Notifiable.startNotification (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.Notifiable.addNotificators (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.Notifiable.clearNotification (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.Notifiable.stopNotification (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.Notifiable.addNotificator (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **INHERITS** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getExpirationDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getClearingDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getSendLimit (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getOutcomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getIncomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer - **INHERITS** -> gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer._processMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer._clearMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.addToQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper - **IMPORTS** -> typing (Runtime module namespace reference)