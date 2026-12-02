# messenger.proto.xmpp.extensions.chat

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.extensions.chat
- **Objects:** 121
- **Updated:** 2026-12-02 11:22:00

## Objects

### messenger.proto.xmpp.extensions.chat

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/extensions/chat.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "CHAT_STATE", 
    "ChatHistoryQuery", 
    "ChatMessage", 
    "ChatMessageHandler", 
    "ChatMessageHolder", 
    "ChatStateExtension", 
    "DataForm", 
    "DelayExtension", 
    "Field", 
    "GetChatHistoryQuery", 
    "IQHandler", 
    "IQ_TYPE", 
    "LOG_CURRENT_EXCEPTION", 
    "MESSAGE_TYPE_ATTR", 
    "MUCEntryQuery", 
    "MUCLeaveQuery", 
    "MessageHandler", 
    "MessageIDExtension", 
    "MessageQuery", 
    "MessageWgSharedExtension", 
    "OwnerConfigurationForm", 
    "OwnerConfigurationFormHandler", 
    "OwnerConfigurationFormQuery", 
    "OwnerConfigurationFormSet", 
    "PRESENCE", 
    "PresenceQuery", 
    "PrivateHistoryItem", 
    "PyExtension", 
    "PyHandler", 
    "PyQuery", 
    "UserRoomConfigurationFormSet", 
    "WgSharedExtension", 
    "_MessageCustomExtension", 
    "_MucPrivilegesExtension", 
    "_NS", 
    "_TAG", 
    "absolute_import", 
    "calendar", 
    "datetime", 
    "json", 
    "time"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.CHAT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVE", 
    "COMPOSING", 
    "GONE", 
    "INACTIVE", 
    "PAUSED", 
    "RANGE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.ChatHistoryQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.ChatMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "accountAffiliation", 
    "accountDBID", 
    "accountName", 
    "accountRole", 
    "body", 
    "isFinalInHistory", 
    "isHistory", 
    "requestID", 
    "sentAt", 
    "state", 
    "uuid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.ChatMessage.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.ChatMessage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.ChatMessageHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.chat.MessageHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.ChatMessageHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_queries.MessageQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.ChatStateExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDefaultData", 
    "getXPath", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.ChatStateExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.ChatStateExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.ChatStateExtension.getXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.ChatStateExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.chat.ChatStateExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.ChatStateExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.DataForm

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.DataForm.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DataForm"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.DataForm.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DataForm"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.DataForm.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DataForm"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.DelayExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### messenger.proto.xmpp.extensions.chat.DelayExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DelayExtension"
}

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### messenger.proto.xmpp.extensions.chat.DelayExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.DelayExtension"
}

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### messenger.proto.xmpp.extensions.chat.Field

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Field(type, var, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "type", 
    "value", 
    "var"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.Field._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.Field._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Field object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.Field._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Field object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.Field.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.Field.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.Field.var

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.chat.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.GetChatHistoryQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.IQHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.IQHandler.getFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.IQHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.IQ_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Logging and Diagnostics

### messenger.proto.xmpp.extensions.chat.MESSAGE_TYPE_ATTR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "NORMAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MUCEntryQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MUCLeaveQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MessageHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_typeAttr", 
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.MessageHandler.getFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.MessageIDExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MessageIDExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageIDExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MessageIDExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageIDExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MessageQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_body", 
    "getBody"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MessageQuery.getBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.wg_items.WgSharedExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQHandler"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Events and Handlers, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.PRESENCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PresenceQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getStatus", 
    "isMucNsUsed", 
    "setArenaGuiLabel", 
    "setGameServerHost", 
    "setIgrID", 
    "setIgrRoomID"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PresenceQuery.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PresenceQuery.isMucNsUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PresenceQuery.setArenaGuiLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.xmpp.extensions.chat.PresenceQuery.setGameServerHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.extensions.chat.PresenceQuery.setIgrID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, igrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PresenceQuery.setIgrRoomID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, igrRoomID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PresenceQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PrivateHistoryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PrivateHistoryItem.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PrivateHistoryItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PrivateHistoryItem.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PrivateHistoryItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_addChildToXPath", 
    "_addSuffixToXPath", 
    "_attributes", 
    "_children", 
    "_getChildData", 
    "_getChildTags", 
    "_getXPathAttr", 
    "_makeAttributesString", 
    "_makeChildrenString", 
    "_name", 
    "clear", 
    "getCData", 
    "getChild", 
    "getChildCount", 
    "getDefaultData", 
    "getName", 
    "getTag", 
    "getXPath", 
    "getXmlNs", 
    "parseTag", 
    "setAttribute", 
    "setChild", 
    "setXmlNs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension._addChildToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.chat.PyExtension._addSuffixToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.chat.PyExtension._getChildData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension._getChildTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension._getXPathAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.chat.PyExtension._makeAttributesString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.PyExtension._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.getCData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.getChildCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.getXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.chat.PyExtension.getXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.setAttribute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.PyExtension.setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyExtension.setXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ext", 
    "clear", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.PyHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.PyHandler.getFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.PyHandler.handleTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.chat.PyQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ext", 
    "_to", 
    "_type", 
    "getTag", 
    "getTo", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyQuery.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyQuery.getTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.PyQuery.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.UserRoomConfigurationFormSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormSet"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.chat.WgSharedExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.WgSharedExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.WgSharedExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.WgSharedExtension.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.WgSharedExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.WgSharedExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.WgSharedExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat._MessageCustomExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat._MessageCustomExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat._MessageCustomExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat._MessageCustomExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat._MessageCustomExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat._NS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BLOCKING_CMD", 
    "CHAT_STATES", 
    "DATA_FORMS", 
    "DELAY", 
    "DISCO_INFO", 
    "DISCO_ITEMS", 
    "MUC_OWNER", 
    "PING", 
    "RESULT_SET_MANAGEMENT", 
    "STANZA_ERROR", 
    "WG_CLIENT", 
    "WG_DISCO_ITEMS", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_ROOMS", 
    "WG_PRIVATE_HISTORY", 
    "WG_SPA_RESOLVER", 
    "WG_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat._TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_LIST", 
    "CREATED_BY", 
    "CRITERION", 
    "DELAY", 
    "ERROR", 
    "FEATURE", 
    "FIELD", 
    "FILTER", 
    "IDENTITY", 
    "ITEM", 
    "LIST", 
    "MESSAGE", 
    "PING", 
    "QUERY", 
    "SET", 
    "UNBLOCK_ITEM", 
    "VALUE", 
    "WG_CLIENT", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_PRIVILEGES", 
    "WG_NICKNAME_PREFIX_SEARCH", 
    "WG_PRIVATE_HISTORY", 
    "X"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication, Maps and Environment

### messenger.proto.xmpp.extensions.chat.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication, Vehicle Customization

### messenger.proto.xmpp.extensions.chat.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.chat.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.chat.datetime"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.extensions.chat.GetChatHistoryQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageIDExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageIDExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.MessageIDExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MessageIDExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.MessageIDExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.ChatStateExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.ChatStateExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.ChatStateExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.ChatStateExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.ChatStateExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.ChatStateExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.ChatStateExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DelayExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.DelayExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.DelayExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DelayExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.DelayExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._MessageCustomExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat._MessageCustomExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat._MessageCustomExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._MessageCustomExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat._MessageCustomExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.ChatMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.ChatMessage - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.ChatMessage.isHistory (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MESSAGE_TYPE_ATTR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.Field - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.Field - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.Field._make (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.Field - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.chat.Field.value (Runtime property descriptor)
- messenger.proto.xmpp.extensions.chat.Field - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.Field._replace (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.Field - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.Field._asdict (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.Field - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.chat.Field.var (Runtime property descriptor)
- messenger.proto.xmpp.extensions.chat.Field - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.chat.Field.type (Runtime property descriptor)
- messenger.proto.xmpp.extensions.chat.MessageQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.MessageQuery.getBody (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PresenceQuery.setArenaGuiLabel (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PresenceQuery.setGameServerHost (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PresenceQuery.getStatus (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PresenceQuery.setIgrRoomID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PresenceQuery.isMucNsUsed (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PresenceQuery.setIgrID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.ChatMessageHandler - **INHERITS** -> messenger.proto.xmpp.extensions.chat.MessageHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.OwnerConfigurationForm.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat - **IMPORTS** -> calendar (Runtime module namespace reference)
- messenger.proto.xmpp.extensions.chat.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.isoformat (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.ctime (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.replace (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.utctimetuple (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.utcoffset (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.utcnow (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.date (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.now (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.dst (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.astimezone (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.strptime (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.fromtimestamp (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.utcfromtimestamp (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.combine (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.timetuple (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.time (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.timetz (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.datetime - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.datetime.tzname (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.CHAT_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageHandler - **INHERITS** -> messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.MessageHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PrivateHistoryItem - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PrivateHistoryItem - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PrivateHistoryItem.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PrivateHistoryItem - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PrivateHistoryItem.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormSet - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormHandler - **INHERITS** -> messenger.proto.xmpp.extensions.shared_handlers.IQHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PyQuery - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.WgSharedExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.WgSharedExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.WgSharedExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.WgSharedExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.WgSharedExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.WgSharedExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.WgSharedExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.UserRoomConfigurationFormSet - **INHERITS** -> messenger.proto.xmpp.extensions.chat.OwnerConfigurationFormSet (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat._NS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PRESENCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat - **IMPORTS** -> json (Runtime module namespace reference)
- messenger.proto.xmpp.extensions.chat.ChatHistoryQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MUCEntryQuery - **INHERITS** -> messenger.proto.xmpp.extensions.shared_queries.PresenceQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.DataForm - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.DataForm - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.DataForm.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DataForm - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.DataForm.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.DataForm - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.DataForm.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.IQHandler - **INHERITS** -> messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.IQHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.PyHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.PyHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.PyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat - **IMPORTS** -> time (Runtime module namespace reference)
- messenger.proto.xmpp.extensions.chat.ChatMessageHolder - **INHERITS** -> messenger.proto.xmpp.extensions.shared_queries.MessageQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension - **INHERITS** -> messenger.proto.xmpp.extensions.wg_items.WgSharedExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat.MessageWgSharedExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.chat._MucPrivilegesExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.chat.MUCLeaveQuery - **INHERITS** -> messenger.proto.xmpp.extensions.shared_queries.PresenceQuery (Runtime class __bases__)