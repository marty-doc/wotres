# messenger.proto.xmpp.XmppServerSettings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/messenger.proto.xmpp.XmppServerSettings
- **Objects:** 29
- **Updated:** 2026-12-02 11:21:59

## Objects

### messenger.proto.xmpp.XmppServerSettings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/XmppServerSettings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CONNECTION_IMPL_TYPE", 
    "ConnectionsIterator", 
    "ContactJID", 
    "IProtoSettings", 
    "LOG_ERROR", 
    "SoftException", 
    "XmppServerSettings", 
    "_NUMBER_OF_ITEMS_IN_SAMPLE", 
    "_makeSample", 
    "_validateConnection", 
    "absolute_import", 
    "getPlayerDatabaseID", 
    "lfilter", 
    "random", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.CONNECTION_IMPL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BOSH", 
    "TCP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "hasNext", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.hasNext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings.ContactJID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getBareJID"
  ], 
  "bases": [
    "messenger.proto.xmpp.jid.JID", 
    "messenger.proto.xmpp.jid._DatabaseIDGetter"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.ContactJID.getBareJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.ContactJID"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.IProtoSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.IProtoSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.IProtoSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.IProtoSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "altConnections", 
    "boshConnections", 
    "clear", 
    "connections", 
    "domain", 
    "enabled", 
    "getChannelByType", 
    "getConnectionsIterator", 
    "getFullJID", 
    "isEnabled", 
    "isMucServiceAllowed", 
    "mucServices", 
    "port", 
    "resource", 
    "update", 
    "userRoomsService"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getChannelByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getConnectionsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getFullJID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.isMucServiceAllowed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.userRoomsService

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.XmppServerSettings.XmppServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings._NUMBER_OF_ITEMS_IN_SAMPLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings._makeSample

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings._validateConnection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Resources and Configuration, Security and Validation

### messenger.proto.xmpp.XmppServerSettings.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.XmppServerSettings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

## Relationships

- messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.hasNext (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.ConnectionsIterator.next (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.update (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getChannelByType (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.isMucServiceAllowed (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getFullJID (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.getConnectionsIterator (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **DECLARES_PROPERTY** -> messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.userRoomsService (Runtime property descriptor)
- messenger.proto.xmpp.XmppServerSettings.XmppServerSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.XmppServerSettings.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings - **IMPORTS** -> random (Runtime module namespace reference)
- messenger.proto.xmpp.XmppServerSettings.IProtoSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.CONNECTION_IMPL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.ContactJID - **INHERITS** -> messenger.proto.xmpp.jid.JID (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.ContactJID - **INHERITS** -> messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.XmppServerSettings.ContactJID - **DECLARES_METHOD** -> messenger.proto.xmpp.XmppServerSettings.ContactJID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.XmppServerSettings.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)