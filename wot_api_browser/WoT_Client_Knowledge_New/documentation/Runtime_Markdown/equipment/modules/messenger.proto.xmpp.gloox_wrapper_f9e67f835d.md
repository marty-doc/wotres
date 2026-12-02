# messenger.proto.xmpp.gloox_wrapper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.gloox_wrapper
- **Objects:** 85
- **Updated:** 2026-12-02 11:22:01

## Objects

### messenger.proto.xmpp.gloox_wrapper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/gloox_wrapper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "CLIENT_LOG_AREA", 
    "CONNECTION_STATE", 
    "ClientDecorator", 
    "ClientEventsHandler", 
    "ClientHolder", 
    "ContactBareJID", 
    "DISCONNECT_REASON", 
    "GLOOX_EVENT", 
    "INBOUND_SUB_BATCH_SIZE", 
    "INBOUND_SUB_INTERVAL", 
    "JID", 
    "LOG_CURRENT_EXCEPTION", 
    "PRESENCE", 
    "Resource", 
    "_GLOOX_EVENTS_LISTENERS", 
    "absolute_import", 
    "defaultdict", 
    "g_logOutput", 
    "makeClanInfo", 
    "makeMucInfo", 
    "makeWGInfoFromPresence", 
    "unicode_from_utf8", 
    "weakref"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.CLIENT_LOG_AREA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BLOCK_LIST", 
    "CONNECTION", 
    "GENERIC", 
    "GLOOX_SOURCE", 
    "GLOOX_XML", 
    "GROUP", 
    "LOGIN", 
    "MESSAGE", 
    "OBSOLETE", 
    "PY_WRAPPER", 
    "RESOURCE", 
    "ROSTER", 
    "SETTINGS", 
    "SUBSCRIPTION", 
    "SYNC", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.CONNECTION_STATE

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

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_ClientDecorator__cancelInboundSubsCallback", 
    "_ClientDecorator__fireInboundSubsEvent", 
    "_ClientDecorator__handleEvent", 
    "_ClientDecorator__invokeInboundSubsCallback", 
    "approveSubscription", 
    "askSubscription", 
    "cancelSubscription", 
    "connect", 
    "connectBosh", 
    "disconnect", 
    "fini", 
    "getClientPresence", 
    "getConnectionAddress", 
    "getConnectionState", 
    "init", 
    "isConnected", 
    "isConnecting", 
    "isDisconnected", 
    "login", 
    "onConnected", 
    "onDisconnected", 
    "onHandleIq", 
    "onHandleMsg", 
    "onHandleMsgError", 
    "onHandlePresence", 
    "onHandlePresenceError", 
    "onLog", 
    "onLogin", 
    "onRosterItemRemoved", 
    "onRosterItemSet", 
    "onRosterQuerySend", 
    "onRosterResultReceived", 
    "onSubscriptionRequest", 
    "registerHandler", 
    "removeContactFromRoster", 
    "removeSubscribeTo", 
    "sendIQ", 
    "sendMUCPresence", 
    "sendMessage", 
    "sendPresence", 
    "setClientPresence", 
    "setContactToRoster", 
    "unregisterHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__cancelInboundSubsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__fireInboundSubsEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__invokeInboundSubsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.approveSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.askSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.cancelSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.connect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.connectBosh

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getClientPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getConnectionAddress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getConnectionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isConnecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, password)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleIq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgID, msgType, body, jidFrom, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleMsgError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgID, msgType, jidFrom, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, priority, status, presence, wgexts, mucInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandlePresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, source, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterItemRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterItemSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, name, groups, to, from_, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterQuerySend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, jid, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterResultReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onSubscriptionRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message, nickname, wgexts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.registerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.removeContactFromRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Matchmaker and Matchmaking, Python API and Object Model

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.removeSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, query)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendMUCPresence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, query)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.setClientPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.setContactToRoster

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Matchmaker and Matchmaking, Python API and Object Model

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.unregisterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_client", 
    "clear", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_clearClient", 
    "_client", 
    "_setClient", 
    "client"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientHolder._clearClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientHolder._client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientHolder._setClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ClientHolder.client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.ContactBareJID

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

### messenger.proto.xmpp.gloox_wrapper.DISCONNECT_REASON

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

### messenger.proto.xmpp.gloox_wrapper.GLOOX_EVENT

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

### messenger.proto.xmpp.gloox_wrapper.INBOUND_SUB_BATCH_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.INBOUND_SUB_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.JID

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

### messenger.proto.xmpp.gloox_wrapper.JID.getBareJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.JID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.JID.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.JID"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.JID.setJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.JID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.JID.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.JID"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.PRESENCE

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

### messenger.proto.xmpp.gloox_wrapper.Resource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Resource__mucInfo", 
    "_Resource__order", 
    "_Resource__wgExts", 
    "getBanInfo", 
    "getClanInfo", 
    "getClientInfo", 
    "getMucInfo", 
    "getOrder", 
    "getTags", 
    "getWgDatabaseID", 
    "getWgNickname", 
    "message", 
    "presence", 
    "priority", 
    "replace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Clans and Team Play, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.getClientInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.getMucInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.getWgDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.getWgNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.Resource.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.defaultdict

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

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.defaultdict"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.g_logOutput

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.makeClanInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.makeMucInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.makeWGInfoFromPresence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.gloox_wrapper.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Social Features and Communication

## Relationships

- messenger.proto.xmpp.gloox_wrapper.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.defaultdict - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.defaultdict.copy (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.JID - **INHERITS** -> messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.JID - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.JID.getResource (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.JID - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.JID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.JID - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.JID.setResource (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.JID - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.JID.setJID (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ContactBareJID - **INHERITS** -> messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ContactBareJID - **INHERITS** -> messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.Resource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.getTags (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.getMucInfo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.replace (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.getOrder (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.getWgDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.Resource.getWgNickname (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.PRESENCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.unregisterHandler (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterItemSet (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.fini (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.connect (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onConnected (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getConnectionState (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isConnecting (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__cancelInboundSubsCallback (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.connectBosh (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterQuerySend (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onLog (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.approveSubscription (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getClientPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.removeContactFromRoster (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.init (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleIq (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendIQ (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendMUCPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.setContactToRoster (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__fireInboundSubsEvent (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterResultReceived (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterItemRemoved (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleMsg (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onSubscriptionRequest (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.cancelSubscription (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__handleEvent (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.setClientPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandlePresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__invokeInboundSubsCallback (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.registerHandler (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.askSubscription (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.removeSubscribeTo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getConnectionAddress (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.login (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onLogin (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleMsgError (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper - **EXPOSES_RUNTIME_INSTANCE** -> messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.gloox_wrapper.CLIENT_LOG_AREA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper - **IMPORTS** -> weakref (Runtime module namespace reference)
- messenger.proto.xmpp.gloox_wrapper.CONNECTION_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.DISCONNECT_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.proto.xmpp.gloox_wrapper.GLOOX_EVENT - **INHERITS** -> __builtin__.object (Runtime class __bases__)