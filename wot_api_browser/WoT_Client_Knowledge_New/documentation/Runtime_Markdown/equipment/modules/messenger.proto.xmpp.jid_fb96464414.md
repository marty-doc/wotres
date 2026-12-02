# messenger.proto.xmpp.jid

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.jid
- **Objects:** 66
- **Updated:** 2026-12-02 11:22:01

## Objects

### messenger.proto.xmpp.jid

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/jid.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BareJID", 
    "ContactBareJID", 
    "ContactJID", 
    "IConnectionManager", 
    "JID", 
    "STANDALONE_CLUSTER_ID", 
    "SequenceIDGenerator", 
    "SoftException", 
    "Template", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "_DatabaseIDGetter", 
    "_counter", 
    "_getSystemChannelNameFormatter", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "g_settings", 
    "long", 
    "makeClanRoomJID", 
    "makeContactJID", 
    "makeSystemRoomJID", 
    "makeUserRoomJID", 
    "random", 
    "time"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.BareJID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_domain", 
    "_node", 
    "getBareJID", 
    "getDomain", 
    "getNode", 
    "getResource", 
    "setDomain", 
    "setJID", 
    "setNode", 
    "setResource"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.BareJID.getBareJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.BareJID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.BareJID.getDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.BareJID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.BareJID.getNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.BareJID"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.jid.BareJID.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.BareJID"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.jid.BareJID.setDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.BareJID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.BareJID.setJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.BareJID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.BareJID.setNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.BareJID"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.jid.BareJID.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.BareJID"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.jid.ContactBareJID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.jid.BareJID", 
    "messenger.proto.xmpp.jid._DatabaseIDGetter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.ContactJID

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

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.ContactJID.getBareJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.ContactJID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Graphics and Rendering, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.jid.JID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_resource", 
    "getBareJID", 
    "getResource", 
    "setJID", 
    "setResource"
  ], 
  "bases": [
    "messenger.proto.xmpp.jid.BareJID"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.JID.getBareJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.JID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.JID.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.JID"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.jid.JID.setJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.JID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.JID.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.JID"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.jid.STANDALONE_CLUSTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.SoftException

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.jid.Template

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_invalid", 
    "delimiter", 
    "idpattern", 
    "pattern", 
    "safe_substitute", 
    "substitute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.Template._invalid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.Template"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.Template.safe_substitute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kws)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.Template"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.Template.substitute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kws)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.Template"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.XMPP_MUC_CHANNEL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid._DatabaseIDGetter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDatabaseID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid._DatabaseIDGetter.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid._DatabaseIDGetter"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid._counter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

**Additional Topics:** Statistics and Analytics, Social Features and Communication

### messenger.proto.xmpp.jid._getSystemChannelNameFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.xmpp.jid.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.jid.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.jid.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.jid.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.makeClanRoomJID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.jid.makeContactJID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dbID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.jid.makeSystemRoomJID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (room=, channelType=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.xmpp.jid.makeUserRoomJID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (room=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.jid.JID - **INHERITS** -> messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.xmpp.jid.JID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.JID.getResource (Runtime class dictionary)
- messenger.proto.xmpp.jid.JID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.JID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.JID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.JID.setResource (Runtime class dictionary)
- messenger.proto.xmpp.jid.JID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.JID.setJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.ContactBareJID - **INHERITS** -> messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.xmpp.jid.ContactBareJID - **INHERITS** -> messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.jid.Template - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.Template - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.Template._invalid (Runtime class dictionary)
- messenger.proto.xmpp.jid.Template - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.Template.safe_substitute (Runtime class dictionary)
- messenger.proto.xmpp.jid.Template - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.Template.substitute (Runtime class dictionary)
- messenger.proto.xmpp.jid - **EXPOSES_RUNTIME_INSTANCE** -> ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- messenger.proto.xmpp.jid - **IMPORTS** -> random (Runtime module namespace reference)
- messenger.proto.xmpp.jid.ContactJID - **INHERITS** -> messenger.proto.xmpp.jid.JID (Runtime class __bases__)
- messenger.proto.xmpp.jid.ContactJID - **INHERITS** -> messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.jid.ContactJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.ContactJID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.SequenceIDGenerator - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- messenger.proto.xmpp.jid.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.SequenceIDGenerator.max (Runtime class dictionary)
- messenger.proto.xmpp.jid.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.SequenceIDGenerator.clear (Runtime class dictionary)
- messenger.proto.xmpp.jid.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.SequenceIDGenerator.next (Runtime class dictionary)
- messenger.proto.xmpp.jid.SequenceIDGenerator - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- messenger.proto.xmpp.jid.BareJID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.BareJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.BareJID.setResource (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.BareJID.getResource (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.BareJID.getDomain (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.BareJID.setNode (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.BareJID.setJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.BareJID.setDomain (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.BareJID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.BareJID.getNode (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.initiateConnection (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.serverUserName (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.setLastLogin (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.connectionMethod (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.isDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.areaID (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.loginName (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.url (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.lastLoginName (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.availableHosts (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.databaseID (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_PROPERTY** -> messenger.proto.xmpp.jid.IConnectionManager.peripheryID (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.IConnectionManager.isStandalone (Runtime class dictionary)
- messenger.proto.xmpp.jid.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- messenger.proto.xmpp.jid.XMPP_MUC_CHANNEL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.long - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.long.conjugate (Runtime class dictionary)
- messenger.proto.xmpp.jid.long - **DECLARES_METHOD** -> messenger.proto.xmpp.jid.long.bit_length (Runtime class dictionary)
- messenger.proto.xmpp.jid - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.proto.xmpp.jid - **IMPORTS** -> time (Runtime module namespace reference)
- messenger.proto.xmpp.jid._DatabaseIDGetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid._DatabaseIDGetter - **DECLARES_METHOD** -> messenger.proto.xmpp.jid._DatabaseIDGetter.getDatabaseID (Runtime class dictionary)