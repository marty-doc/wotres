# gui.gift_system.proxy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.proxy
- **Objects:** 25
- **Updated:** 2026-12-02 11:05:50

## Objects

### gui.gift_system.proxy

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/proxy.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GiftEventID", 
    "GiftSystemMessagesProxy", 
    "IGiftSystemController", 
    "IncomeSysMessage", 
    "ServiceChannelFormatter", 
    "_logger", 
    "dependency", 
    "logging", 
    "makeTupleByDict"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.GiftEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEV_TEST", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.proxy.GiftSystemMessagesProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GiftSystemMessagesProxy__giftSystemCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.GiftSystemMessagesProxy.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.GiftSystemMessagesProxy"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.IGiftSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getEventHub", 
    "getSettings", 
    "onEventHubsCreated", 
    "onEventHubsDestroyed", 
    "requestWebState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.gift_system.proxy.IGiftSystemController.getEventHub

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.IGiftSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.proxy.IGiftSystemController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.IGiftSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Resources and Configuration

### gui.gift_system.proxy.IGiftSystemController.requestWebState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.IGiftSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.gift_system.proxy.IncomeSysMessage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

IncomeSysMessage(eventID, senderID, giftItemID, meta, executionTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "eventID", 
    "executionTime", 
    "giftItemID", 
    "meta", 
    "senderID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.proxy.IncomeSysMessage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.IncomeSysMessage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new IncomeSysMessage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.IncomeSysMessage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new IncomeSysMessage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.IncomeSysMessage.eventID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.proxy.IncomeSysMessage.executionTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.IncomeSysMessage.giftItemID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.IncomeSysMessage.meta

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.IncomeSysMessage.senderID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.gift_system.proxy.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.proxy.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.proxy.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.proxy._logger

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

### gui.gift_system.proxy.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.gift_system.proxy.IGiftSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.gift_system.proxy.IGiftSystemController - **DECLARES_METHOD** -> gui.gift_system.proxy.IGiftSystemController.getSettings (Runtime class dictionary)
- gui.gift_system.proxy.IGiftSystemController - **DECLARES_METHOD** -> gui.gift_system.proxy.IGiftSystemController.getEventHub (Runtime class dictionary)
- gui.gift_system.proxy.IGiftSystemController - **DECLARES_METHOD** -> gui.gift_system.proxy.IGiftSystemController.requestWebState (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.proxy.ServiceChannelFormatter - **DECLARES_METHOD** -> gui.gift_system.proxy.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter - **DECLARES_METHOD** -> gui.gift_system.proxy.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter - **DECLARES_METHOD** -> gui.gift_system.proxy.ServiceChannelFormatter.format (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter - **DECLARES_METHOD** -> gui.gift_system.proxy.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter - **DECLARES_METHOD** -> gui.gift_system.proxy.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- gui.gift_system.proxy - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.gift_system.proxy.IncomeSysMessage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.proxy.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.proxy.IncomeSysMessage.eventID (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage - **DECLARES_METHOD** -> gui.gift_system.proxy.IncomeSysMessage._make (Runtime class dictionary)
- gui.gift_system.proxy.IncomeSysMessage - **DECLARES_METHOD** -> gui.gift_system.proxy.IncomeSysMessage._replace (Runtime class dictionary)
- gui.gift_system.proxy.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.proxy.IncomeSysMessage.meta (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage - **DECLARES_METHOD** -> gui.gift_system.proxy.IncomeSysMessage._asdict (Runtime class dictionary)
- gui.gift_system.proxy.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.proxy.IncomeSysMessage.giftItemID (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.proxy.IncomeSysMessage.executionTime (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.proxy.IncomeSysMessage.senderID (Runtime property descriptor)
- gui.gift_system.proxy - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.proxy - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.gift_system.proxy.GiftSystemMessagesProxy - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- gui.gift_system.proxy.GiftSystemMessagesProxy - **DECLARES_METHOD** -> gui.gift_system.proxy.GiftSystemMessagesProxy.format (Runtime class dictionary)
- gui.gift_system.proxy.GiftEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)