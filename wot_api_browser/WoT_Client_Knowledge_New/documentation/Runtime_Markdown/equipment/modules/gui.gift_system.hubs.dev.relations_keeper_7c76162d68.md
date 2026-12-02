# gui.gift_system.hubs.dev.relations_keeper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.hubs.dev.relations_keeper
- **Objects:** 33
- **Updated:** 2026-12-02 11:05:49

## Objects

### gui.gift_system.hubs.dev.relations_keeper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/hubs/dev/relations_keeper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "GiftEventBaseKeeper", 
    "GiftEventDevKeeper", 
    "IDevMessagesPusher", 
    "_logger", 
    "logging", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper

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

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getClearingDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getExpirationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getIncomeRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getOutcomeRelations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getSendLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.isMessagesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.isMessagesSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageData, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (messenger, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_formatMessage", 
    "_processIncomeMessage", 
    "_processOutcomeMessage", 
    "_processWebState", 
    "processWebState"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processIncomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processOutcomeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outcomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper.processWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatMessage", 
    "_pushClientMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher._pushClientMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.hubs.dev.relations_keeper._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

## Relationships

- gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.gift_system.hubs.dev.relations_keeper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper - **INHERITS** -> gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper - **INHERITS** -> gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **INHERITS** -> gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getExpirationDelta (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getClearingDelta (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getSendLimit (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.reset (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getOutcomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper - **DECLARES_METHOD** -> gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getIncomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.gift_system.hubs.dev.relations_keeper - **IMPORTS** -> typing (Runtime module namespace reference)