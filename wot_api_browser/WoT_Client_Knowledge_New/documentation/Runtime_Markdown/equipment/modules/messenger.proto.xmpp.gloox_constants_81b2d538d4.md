# messenger.proto.xmpp.gloox_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.gloox_constants
- **Objects:** 58
- **Updated:** 2026-12-02 11:22:01

## Objects

### messenger.proto.xmpp.gloox_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/gloox_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_STATE", 
    "CONNECTION_IMPL_TYPE", 
    "CONNECTION_STATE", 
    "DISCONNECT_REASON", 
    "ERROR_TYPE", 
    "GLOOX_EVENT", 
    "GLOOX_EVENTS_NAMES", 
    "INBOUND_SUB_BATCH_SIZE", 
    "INBOUND_SUB_INTERVAL", 
    "IQ_TYPE", 
    "LOG_LEVEL", 
    "LOG_SOURCE", 
    "MESSAGE_TYPE", 
    "MESSAGE_TYPE_ATTR", 
    "MESSAGE_TYPE_TO_ATTR", 
    "PRESENCE", 
    "PRESENCES_NAMES", 
    "PRESENCES_ORDER", 
    "ROSTER_CONTEXT", 
    "SUBSCRIPTION", 
    "SUBSCRIPTION_NAMES", 
    "_XmppClient", 
    "absolute_import", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants.CHAT_STATE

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

### messenger.proto.xmpp.gloox_constants.CONNECTION_IMPL_TYPE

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

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.gloox_constants.CONNECTION_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTHENTICATING", 
    "CONNECTED", 
    "CONNECTING", 
    "DISCONNECTED", 
    "INITIALIZING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.gloox_constants.DISCONNECT_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AUTHENTICATION", 
    "BY_REQUEST", 
    "OTHER_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants.ERROR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AUTH", 
    "CANCEL", 
    "MODIFY", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants.GLOOX_EVENT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ALL", 
    "CONNECTED", 
    "DISCONNECTED", 
    "IQ", 
    "LOG", 
    "LOGIN", 
    "MESSAGE", 
    "MESSAGE_ERROR", 
    "PRESENCE", 
    "PRESENCE_ERROR", 
    "ROSTER_ITEM_REMOVED", 
    "ROSTER_ITEM_SET", 
    "ROSTER_QUERY", 
    "ROSTER_RESULT", 
    "SUBSCRIPTION_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.gloox_constants.INBOUND_SUB_BATCH_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants.INBOUND_SUB_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants.IQ_TYPE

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

### messenger.proto.xmpp.gloox_constants.LOG_LEVEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEBUG", 
    "ERROR", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants.LOG_SOURCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CLIENT", 
    "CLIENT_BASE", 
    "COMPONENT", 
    "CONNECTION_BOSH", 
    "CONNECTION_HTTP_PROXY", 
    "CONNECTION_S5_PROXY", 
    "CONNECTION_TCP_BASE", 
    "CONNECTION_TCP_CLIENT", 
    "CONNECTION_TCP_SERVER", 
    "CONNECTION_TLS", 
    "DND", 
    "PARSER", 
    "S5B_MANAGER", 
    "S5_BYTES_STREAM", 
    "UNKNOWN", 
    "USER", 
    "XML_INCOMING", 
    "XML_OUTGOING", 
    "XML_STREAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants.MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants.MESSAGE_TYPE_ATTR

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

### messenger.proto.xmpp.gloox_constants.PRESENCE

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

### messenger.proto.xmpp.gloox_constants.ROSTER_CONTEXT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PUSH_ROSTER_ITEM", 
    "REMOVE_ROSTER_ITEM", 
    "REQUEST_ROSTER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.gloox_constants.SUBSCRIPTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "PENDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ConnectionState", 
    "DISCONNECT_AUTHENTICATION", 
    "DISCONNECT_BY_REQUEST", 
    "DISCONNECT_OTHER_ERROR", 
    "DisconnectReason", 
    "IQ", 
    "IQ_TYPE_ERROR", 
    "IQ_TYPE_GET", 
    "IQ_TYPE_INVALID", 
    "IQ_TYPE_RESULT", 
    "IQ_TYPE_SET", 
    "LOG_LEVEL_DEBUG", 
    "LOG_LEVEL_ERROR", 
    "LOG_LEVEL_WARNING", 
    "LogLevel", 
    "PRESENCE_AVAILABLE", 
    "PRESENCE_AWAY", 
    "PRESENCE_CHAT", 
    "PRESENCE_DND", 
    "PRESENCE_UNAVAILABLE", 
    "PRESENCE_UNKNOWN", 
    "PRESENCE_XA", 
    "Presence", 
    "STATE_AUTHENTICATING", 
    "STATE_CONNECTED", 
    "STATE_CONNECTING", 
    "STATE_DISCONNECTED", 
    "STATE_INITIALIZING", 
    "SUBSCRIPTION_OFF", 
    "SUBSCRIPTION_ON", 
    "SUBSCRIPTION_PENDING", 
    "Subscription", 
    "add", 
    "addStanzaFilter", 
    "connect", 
    "connectBosh", 
    "connectionState", 
    "disconnect", 
    "fullJid", 
    "login", 
    "onConnect", 
    "onDisconnect", 
    "onHandleIq", 
    "onHandleMsg", 
    "onHandleMsgError", 
    "onHandlePresence", 
    "onHandlePresenceError", 
    "onLog", 
    "onNewRosterItem", 
    "onReady", 
    "onRosterItemRemove", 
    "onRosterQuerySend", 
    "onRosterResultReceived", 
    "onSubscribe", 
    "presence", 
    "remove", 
    "removeStanzaFilter", 
    "sendCustomMessage", 
    "sendCustomPresence", 
    "sendCustomQuery", 
    "sendMUCPresence", 
    "setSubscribed", 
    "setUnsubscribed", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.ConnectionState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  STATE_AUTHENTICATING

  STATE_DISCONNECTED

  STATE_CONNECTING

  STATE_CONNECTED

  STATE_INITIALIZING

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.DisconnectReason

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  DISCONNECT_AUTHENTICATION

  DISCONNECT_BY_REQUEST

  DISCONNECT_OTHER_ERROR

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.IQ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  IQ_TYPE_RESULT

  IQ_TYPE_INVALID

  IQ_TYPE_ERROR

  IQ_TYPE_SET

  IQ_TYPE_GET

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.LogLevel

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  LOG_LEVEL_WARNING

  LOG_LEVEL_DEBUG

  LOG_LEVEL_ERROR

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Logging and Diagnostics, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.Presence

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  PRESENCE_DND

  PRESENCE_AWAY

  PRESENCE_UNKNOWN

  PRESENCE_XA

  PRESENCE_UNAVAILABLE

  PRESENCE_AVAILABLE

  PRESENCE_CHAT

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.Subscription

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  SUBSCRIPTION_OFF

  SUBSCRIPTION_ON

  SUBSCRIPTION_PENDING

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.add

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

add(self: BigWorld.XmppClient, bareJid: unicode, name: Optional[unicode] = None, groups: Optional[BW::ScriptObject] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.addStanzaFilter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStanzaFilter(self: BigWorld.XmppClient, arg0: unicode, arg1: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.connect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

connect(self: BigWorld.XmppClient, fullJid: unicode, host: Optional[unicode] = None, port: Optional[int] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.connectBosh

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

connectBosh(self: BigWorld.XmppClient, fullJid: unicode, host: unicode, port: int, path: unicode, xmppHost: Optional[unicode] = None, xmppPort: Optional[int] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, File System and Packages, Localization and Text

### messenger.proto.xmpp.gloox_constants._XmppClient.connectionState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.disconnect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disconnect(self: BigWorld.XmppClient) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.fullJid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.login

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

login(self: BigWorld.XmppClient, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onConnect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onDisconnect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandleIq

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandleMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandleMsgError

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandlePresence

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandlePresenceError

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onLog

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onNewRosterItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onRosterItemRemove

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onRosterQuerySend

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onRosterResultReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.onSubscribe

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.presence

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(self: BigWorld.XmppClient, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.removeStanzaFilter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStanzaFilter(self: BigWorld.XmppClient, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomMessage

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

sendCustomMessage(self: BigWorld.XmppClient, arg0: int, arg1: unicode, arg2: unicode, arg3: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomPresence

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

sendCustomPresence(self: BigWorld.XmppClient, presence: int, to: unicode = u'', extsClient: unicode = u'', status: BW::ScriptTuple = ()) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomQuery

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

sendCustomQuery(self: BigWorld.XmppClient, arg0: int, arg1: unicode, arg2: unicode) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.sendMUCPresence

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

sendMUCPresence(self: BigWorld.XmppClient, presence: int, to: unicode = u'', password: unicode = u'') -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.gloox_constants._XmppClient.setSubscribed

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setSubscribed(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Events and Handlers, Localization and Text

### messenger.proto.xmpp.gloox_constants._XmppClient.setUnsubscribed

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setUnsubscribed(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Events and Handlers, Localization and Text

### messenger.proto.xmpp.gloox_constants._XmppClient.subscribe

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

subscribe(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Events and Handlers, Localization and Text

### messenger.proto.xmpp.gloox_constants._XmppClient.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

unsubscribe(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Events and Handlers, Localization and Text

### messenger.proto.xmpp.gloox_constants.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.proto.xmpp.gloox_constants.PRESENCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants._XmppClient - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.setSubscribed (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.presence (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onHandleMsgError (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.connectionState (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.subscribe (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onHandlePresenceError (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.setUnsubscribed (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.connectBosh (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomQuery (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onRosterQuerySend (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onLog (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onConnect (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onReady (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onNewRosterItem (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.ConnectionState (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onHandleIq (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.add (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.sendMUCPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onRosterItemRemove (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onRosterResultReceived (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.Subscription (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.connect (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onDisconnect (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onHandleMsg (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.addStanzaFilter (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onHandlePresence (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.unsubscribe (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.DisconnectReason (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.IQ (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.Presence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.remove (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomMessage (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.LogLevel (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.onSubscribe (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.login (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_constants._XmppClient.removeStanzaFilter (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient - **DECLARES_PROPERTY** -> messenger.proto.xmpp.gloox_constants._XmppClient.fullJid (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants.ERROR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.LOG_SOURCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.MESSAGE_TYPE_ATTR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.CHAT_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.SUBSCRIPTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.CONNECTION_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.LOG_LEVEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.DISCONNECT_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.ROSTER_CONTEXT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.CONNECTION_IMPL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.proto.xmpp.gloox_constants.GLOOX_EVENT - **INHERITS** -> __builtin__.object (Runtime class __bases__)