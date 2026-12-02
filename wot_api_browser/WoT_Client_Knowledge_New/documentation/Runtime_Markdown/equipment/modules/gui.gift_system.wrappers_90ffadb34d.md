# gui.gift_system.wrappers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.gift_system.wrappers
- **Objects:** 48
- **Updated:** 2026-12-02 11:05:51

## Objects

### gui.gift_system.wrappers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/wrappers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "GiftsHistoryData", 
    "GiftsWebState", 
    "IncomeSysMessage", 
    "OpenedGiftData", 
    "SendGiftResponse", 
    "filterGiftHubsAction", 
    "hasGiftEventHub", 
    "ifMessagesAllowed", 
    "ifMessagesEnabled", 
    "namedtuple", 
    "skipNoHubsAction", 
    "wraps"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsHistoryData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GiftsHistoryData(aggregated, detailed)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aggregated", 
    "detailed"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsHistoryData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsHistoryData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GiftsHistoryData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsHistoryData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GiftsHistoryData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsHistoryData.aggregated

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsHistoryData.detailed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsHistoryData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GiftsWebState(sendLimit, expireTime, expireDelta, executionTime, state)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "executionTime", 
    "expireDelta", 
    "expireTime", 
    "sendLimit", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GiftsWebState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GiftsWebState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState.executionTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState.expireDelta

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState.expireTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState.sendLimit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.GiftsWebState.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.GiftsWebState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.IncomeSysMessage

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

### gui.gift_system.wrappers.IncomeSysMessage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.IncomeSysMessage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new IncomeSysMessage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.IncomeSysMessage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new IncomeSysMessage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.IncomeSysMessage.eventID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.wrappers.IncomeSysMessage.executionTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.IncomeSysMessage.giftItemID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.IncomeSysMessage.meta

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.IncomeSysMessage.senderID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.IncomeSysMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.OpenedGiftData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OpenedGiftData(senderID, metaInfo)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "metaInfo", 
    "senderID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.OpenedGiftData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.OpenedGiftData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OpenedGiftData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.OpenedGiftData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OpenedGiftData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.OpenedGiftData.metaInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.OpenedGiftData.senderID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.OpenedGiftData"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SendGiftResponse(state, receiverID, outCount, entitlementCode, meta, executionTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entitlementCode", 
    "executionTime", 
    "meta", 
    "outCount", 
    "receiverID", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SendGiftResponse object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SendGiftResponse object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse.entitlementCode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse.executionTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse.meta

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse.outCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse.receiverID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.SendGiftResponse.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.wrappers.SendGiftResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.gift_system.wrappers.filterGiftHubsAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.hasGiftEventHub

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.gift_system.wrappers.ifMessagesAllowed

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.ifMessagesEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.skipNoHubsAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.gift_system.wrappers.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.gift_system.wrappers.IncomeSysMessage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.IncomeSysMessage.eventID (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage - **DECLARES_METHOD** -> gui.gift_system.wrappers.IncomeSysMessage._make (Runtime class dictionary)
- gui.gift_system.wrappers.IncomeSysMessage - **DECLARES_METHOD** -> gui.gift_system.wrappers.IncomeSysMessage._replace (Runtime class dictionary)
- gui.gift_system.wrappers.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.IncomeSysMessage.meta (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage - **DECLARES_METHOD** -> gui.gift_system.wrappers.IncomeSysMessage._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.IncomeSysMessage.giftItemID (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.IncomeSysMessage.executionTime (Runtime property descriptor)
- gui.gift_system.wrappers.IncomeSysMessage - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.IncomeSysMessage.senderID (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsHistoryData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.GiftsHistoryData - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.GiftsHistoryData.detailed (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsHistoryData - **DECLARES_METHOD** -> gui.gift_system.wrappers.GiftsHistoryData._make (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsHistoryData - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.GiftsHistoryData.aggregated (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsHistoryData - **DECLARES_METHOD** -> gui.gift_system.wrappers.GiftsHistoryData._replace (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsHistoryData - **DECLARES_METHOD** -> gui.gift_system.wrappers.GiftsHistoryData._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.SendGiftResponse - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_METHOD** -> gui.gift_system.wrappers.SendGiftResponse._make (Runtime class dictionary)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.SendGiftResponse.entitlementCode (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.SendGiftResponse.outCount (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.SendGiftResponse.receiverID (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.SendGiftResponse.meta (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_METHOD** -> gui.gift_system.wrappers.SendGiftResponse._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_METHOD** -> gui.gift_system.wrappers.SendGiftResponse._replace (Runtime class dictionary)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.SendGiftResponse.executionTime (Runtime property descriptor)
- gui.gift_system.wrappers.SendGiftResponse - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.SendGiftResponse.state (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.GiftsWebState - **DECLARES_METHOD** -> gui.gift_system.wrappers.GiftsWebState._make (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsWebState - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.GiftsWebState.expireTime (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState - **DECLARES_METHOD** -> gui.gift_system.wrappers.GiftsWebState._replace (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsWebState - **DECLARES_METHOD** -> gui.gift_system.wrappers.GiftsWebState._asdict (Runtime class dictionary)
- gui.gift_system.wrappers.GiftsWebState - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.GiftsWebState.expireDelta (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.GiftsWebState.executionTime (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.GiftsWebState.state (Runtime property descriptor)
- gui.gift_system.wrappers.GiftsWebState - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.GiftsWebState.sendLimit (Runtime property descriptor)
- gui.gift_system.wrappers.OpenedGiftData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.wrappers.OpenedGiftData - **DECLARES_METHOD** -> gui.gift_system.wrappers.OpenedGiftData._make (Runtime class dictionary)
- gui.gift_system.wrappers.OpenedGiftData - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.OpenedGiftData.senderID (Runtime property descriptor)
- gui.gift_system.wrappers.OpenedGiftData - **DECLARES_PROPERTY** -> gui.gift_system.wrappers.OpenedGiftData.metaInfo (Runtime property descriptor)
- gui.gift_system.wrappers.OpenedGiftData - **DECLARES_METHOD** -> gui.gift_system.wrappers.OpenedGiftData._replace (Runtime class dictionary)
- gui.gift_system.wrappers.OpenedGiftData - **DECLARES_METHOD** -> gui.gift_system.wrappers.OpenedGiftData._asdict (Runtime class dictionary)