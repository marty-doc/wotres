# one_time_gift.gui.messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.messages
- **Objects:** 15
- **Updated:** 2026-12-02 11:22:14

## Objects

### one_time_gift.gui.messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ISystemMessages", 
    "NotificationPriorityLevel", 
    "OTG_ERROR_CODES", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "pushOTGErrorNotificationFromCode", 
    "pushOTGNotActiveErrorNotification", 
    "pushOTGNotAvailableErrorNotification", 
    "pushOTGRewardReceivedErrorNotification"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.messages.ISystemMessages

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

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.messages.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### one_time_gift.gui.messages.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.messages.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.messages.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.messages.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.messages.ISystemMessages"
}

**Additional Topics:** User Interface, Platform and System Integration

### one_time_gift.gui.messages.NotificationPriorityLevel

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

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.messages.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.messages.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.messages.OTG_ERROR_CODES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DISABLED", 
    "NOT_ACTIVE", 
    "NOT_AVAILABLE", 
    "NOT_OWNED", 
    "RENTED", 
    "REWARD_RECEIVED", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.messages.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### one_time_gift.gui.messages.pushOTGErrorNotificationFromCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (errStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.messages.pushOTGNotActiveErrorNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.messages.pushOTGNotAvailableErrorNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### one_time_gift.gui.messages.pushOTGRewardReceivedErrorNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

## Relationships

- one_time_gift.gui.messages - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.messages - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- one_time_gift.gui.messages.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.messages.ISystemMessages - **DECLARES_METHOD** -> one_time_gift.gui.messages.ISystemMessages.init (Runtime class dictionary)
- one_time_gift.gui.messages.ISystemMessages - **DECLARES_PROPERTY** -> one_time_gift.gui.messages.ISystemMessages.proto (Runtime property descriptor)
- one_time_gift.gui.messages.ISystemMessages - **DECLARES_METHOD** -> one_time_gift.gui.messages.ISystemMessages.destroy (Runtime class dictionary)
- one_time_gift.gui.messages.ISystemMessages - **DECLARES_METHOD** -> one_time_gift.gui.messages.ISystemMessages.pushMessage (Runtime class dictionary)
- one_time_gift.gui.messages.ISystemMessages - **DECLARES_METHOD** -> one_time_gift.gui.messages.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- one_time_gift.gui.messages.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.messages.NotificationPriorityLevel - **DECLARES_METHOD** -> one_time_gift.gui.messages.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- one_time_gift.gui.messages.OTG_ERROR_CODES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.messages - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)