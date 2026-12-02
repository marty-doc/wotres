# gui.gift_system.hubs.base.messenger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.base.messenger
- **Objects:** 30
- **Updated:** 2026-12-02 11:05:48

## Objects

### gui.gift_system.hubs.base.messenger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/base/messenger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseMessegesDelayer", 
    "GiftEventBaseMessenger", 
    "GiftMessageType", 
    "IGiftEventMessenger", 
    "ifMessagesAllowed", 
    "ifMessagesEnabled", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer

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

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Timers and Scheduling

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer._clearMessagesQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer._processMessagesQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer"
}

**Additional Topics:** Platform and System Integration, User Interface, Matchmaker and Matchmaking, Social Features and Communication

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.addToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, msgData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Timers and Scheduling

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Timers and Scheduling

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GiftEventBaseMessenger__isMessagesAllowed", 
    "_pushHistoryMessage", 
    "_pushIncomeMessage", 
    "_pushOutcomeMessage", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "pushHistoryMessage", 
    "pushIncomeMessage", 
    "pushOutcomeMessage", 
    "setMessagesAllowed", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushHistoryMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outcomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushHistoryMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.setMessagesAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.base.messenger.GiftMessageType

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

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.GiftMessageType._member_type_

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
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftMessageType"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "pushHistoryMessage", 
    "pushIncomeMessage", 
    "pushOutcomeMessage", 
    "setMessagesAllowed"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushHistoryMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outcomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.setMessagesAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMessagesAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.ifMessagesAllowed

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.gift_system.hubs.base.messenger.ifMessagesEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

## Relationships

- gui.gift_system.hubs.base.messenger.GiftMessageType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.gift_system.hubs.base.messenger.GiftMessageType - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftMessageType._member_type_ (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger - **INHERITS** -> gui.gift_system.hubs.subsystems.BaseMessegesDelayer (Runtime class __bases__)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.IGiftEventMessenger.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.IGiftEventMessenger.setMessagesAllowed (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.IGiftEventMessenger.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer - **INHERITS** -> gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.BaseMessegesDelayer._processMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.BaseMessegesDelayer._clearMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.addToQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **INHERITS** -> gui.gift_system.hubs.base.messenger.IGiftEventMessenger (Runtime class __bases__)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.setMessagesAllowed (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger - **DECLARES_METHOD** -> gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushOutcomeMessage (Runtime class dictionary)