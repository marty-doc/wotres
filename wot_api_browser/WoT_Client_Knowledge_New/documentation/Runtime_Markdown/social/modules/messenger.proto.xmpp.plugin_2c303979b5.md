# messenger.proto.xmpp.plugin

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.xmpp.plugin
- **Objects:** 205
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.plugin

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/plugin.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ClientDecorator", 
    "ConnectionHandler", 
    "ContactsManager", 
    "IProtoPlugin", 
    "LogHandler", 
    "MessagesManager", 
    "NicknameResolver", 
    "XmppClanListener", 
    "XmppPlugin", 
    "absolute_import", 
    "g_settings"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ClientDecorator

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__cancelInboundSubsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__fireInboundSubsEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__invokeInboundSubsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.approveSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.askSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.cancelSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.connect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.connectBosh

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.getClientPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.getConnectionAddress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.getConnectionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.isConnecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, password)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onHandleIq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onHandleMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgID, msgType, body, jidFrom, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onHandleMsgError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgID, msgType, jidFrom, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onHandlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, priority, status, presence, wgexts, mucInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onHandlePresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, source, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onRosterItemRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onRosterItemSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, name, groups, to, from_, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onRosterQuerySend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, jid, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onRosterResultReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.onSubscriptionRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message, nickname, wgexts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.registerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.removeContactFromRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.removeSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.sendIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, query)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.sendMUCPresence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.sendPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, query)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.setClientPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.setContactToRoster

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking, Python API and Object Model

### messenger.proto.xmpp.plugin.ClientDecorator.unregisterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### messenger.proto.xmpp.plugin.ConnectionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ConnectionHandler__cancelConnectingWatchdog", 
    "_ConnectionHandler__cancelReconnectCallback", 
    "_ConnectionHandler__cancelReqTokenCallback", 
    "_ConnectionHandler__doConnect", 
    "_ConnectionHandler__doLogin", 
    "_ConnectionHandler__doNextConnect", 
    "_ConnectionHandler__doNextLogin", 
    "_ConnectionHandler__handleConnect", 
    "_ConnectionHandler__handleDisconnect", 
    "_ConnectionHandler__handleIQ", 
    "_ConnectionHandler__handleLogin", 
    "_ConnectionHandler__handleTokenError", 
    "_ConnectionHandler__invokeConnectFailedEvent", 
    "_ConnectionHandler__loadConnectingWatchdog", 
    "_ConnectionHandler__onConnectingWatchdog", 
    "_ConnectionHandler__onPingTimeout", 
    "_ConnectionHandler__onPingTimeoutConfirmed", 
    "_ConnectionHandler__sendPing", 
    "_ConnectionHandler__startPing", 
    "_ConnectionHandler__stopPing", 
    "clear", 
    "connect", 
    "connectionMgr", 
    "disconnect", 
    "isInGameServer", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelConnectingWatchdog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelReconnectCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelReqTokenCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doConnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doNextConnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doNextLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleConnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleDisconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleTokenError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__invokeConnectFailedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tries)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__loadConnectingWatchdog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onConnectingWatchdog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onPingTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols, Timers and Scheduling

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onPingTimeoutConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols, Timers and Scheduling

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__sendPing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__startPing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__stopPing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler.isInGameServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ConnectionHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### messenger.proto.xmpp.plugin.ContactsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "_ContactsManager__addTasks", 
    "_ContactsManager__cooldown", 
    "_ContactsManager__handleConnected", 
    "_ContactsManager__handleDisconnected", 
    "_ContactsManager__handleIQ", 
    "_ContactsManager__handlePresence", 
    "_ContactsManager__handleRosterItemRemoved", 
    "_ContactsManager__handleRosterItemSet", 
    "_ContactsManager__handleRosterQuery", 
    "_ContactsManager__handleRosterResult", 
    "_ContactsManager__handleSubscriptionRequest", 
    "_ContactsManager__makeChangeGroupsChain", 
    "_ContactsManager__makeRemoveItemsByGroupChain", 
    "_ContactsManager__me_onPluginConnectFailed", 
    "_ContactsManager__ms_onUserPreferencesUpdated", 
    "_ContactsManager__onSeqTaskRequested", 
    "_ContactsManager__onSeqsInited", 
    "_ContactsManager__presence", 
    "_ContactsManager__rqRestrictions", 
    "_ContactsManager__seq", 
    "_ContactsManager__subsBatch", 
    "_ContactsManager__subsRestrictions", 
    "_ContactsManager__tasks", 
    "_ContactsManager__us_onRestoredFromCache", 
    "_ContactsManager__voip", 
    "_checkCooldown", 
    "_processCooldown", 
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "canApproveFriendship", 
    "canCancelFriendship", 
    "cancelFriendship", 
    "clear", 
    "getFriendshipRqs", 
    "getUserScope", 
    "isInited", 
    "moveFriendToGroup", 
    "playerCtx", 
    "registerHandlers", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "switch", 
    "unregisterHandlers", 
    "unsetMuted", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__addTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, jid, shadowMode, *tasks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterItemRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterItemSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, name, groups, sub, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterQuery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, jid, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, generator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleSubscriptionRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__makeChangeGroupsChain

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__makeRemoveItemsByGroupChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__me_onPluginConnectFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType, _, tries)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__ms_onUserPreferencesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__onSeqTaskRequested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__onSeqsInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__us_onRestoredFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateGenerator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### messenger.proto.xmpp.plugin.ContactsManager._checkCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager._processCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### messenger.proto.xmpp.plugin.ContactsManager.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.addGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.addIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.approveFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.canApproveFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.canCancelFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.cancelFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.getFriendshipRqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.getUserScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.moveFriendToGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.ContactsManager.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.removeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.removeNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.renameGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.requestFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

### messenger.proto.xmpp.plugin.ContactsManager.setMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.setNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.ContactsManager.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.ContactsManager.unsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.IProtoPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.IProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.IProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.IProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.IProtoPlugin.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### messenger.proto.xmpp.plugin.IProtoPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.IProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.IProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.IProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### messenger.proto.xmpp.plugin.LogHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LogHandler__handleLog", 
    "_LogHandler__loggers", 
    "clear", 
    "getNames", 
    "logger", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.LogHandler._LogHandler__handleLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, source, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.LogHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.LogHandler.getNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.LogHandler.logger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### messenger.proto.xmpp.plugin.LogHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.LogHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.MessagesManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_MessagesManager__chatSessions", 
    "_MessagesManager__clearData", 
    "_MessagesManager__cooldown", 
    "_MessagesManager__cs_onChannelsRestoredFromCache", 
    "_MessagesManager__handleDisconnected", 
    "_MessagesManager__handleIQ", 
    "_MessagesManager__handleLogin", 
    "_MessagesManager__handleMessage", 
    "_MessagesManager__handleMessageError", 
    "_MessagesManager__handlePresence", 
    "_MessagesManager__handlePresenceError", 
    "_MessagesManager__limits", 
    "_MessagesManager__me_onUserActionReceived", 
    "_MessagesManager__me_onUserStatusUpdated", 
    "_MessagesManager__me_onUsersListReceived", 
    "_MessagesManager__msgFilters", 
    "_MessagesManager__muc", 
    "_MessagesManager__pending", 
    "_MessagesManager__receivedTags", 
    "_MessagesManager__setJoined", 
    "_addCommonChannelToStorage", 
    "_addSysChannelsToStorage", 
    "channelsStorage", 
    "clear", 
    "createUserRoom", 
    "isInCooldown", 
    "joinToMUC", 
    "leaveFromMUC", 
    "registerHandlers", 
    "requestChatSessionHistory", 
    "sendChatMessage", 
    "sendGroupChatMessage", 
    "sendNonFriendMessagesRestrictedNotification", 
    "sendPrivateMessagesRestrictedNotification", 
    "setFilters", 
    "startChatSession", 
    "stopChatSession", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__clearData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateGenerator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, msgType, body, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleMessageError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __, ___, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handlePresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__setJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isJoined)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._addCommonChannelToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager._addSysChannelsToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.createUserRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.joinToMUC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.leaveFromMUC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.MessagesManager.requestChatSessionHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.plugin.MessagesManager.sendChatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.sendGroupChatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.sendNonFriendMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

### messenger.proto.xmpp.plugin.MessagesManager.sendPrivateMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.startChatSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.stopChatSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.MessagesManager.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.NicknameResolver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_NicknameResolver__doCallback", 
    "_NicknameResolver__handleDisconnected", 
    "_NicknameResolver__handleIQ", 
    "clear", 
    "registerHandlers", 
    "resolve", 
    "unregisterHandlers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__doCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__handleDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.NicknameResolver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.NicknameResolver.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.NicknameResolver.resolve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.NicknameResolver.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_XmppClanListener__addClanChannelToStorage", 
    "_XmppClanListener__ce_onChannelDestroyed", 
    "_XmppClanListener__ce_onChannelInited", 
    "_XmppClanListener__ce_onMembersListChanged", 
    "_XmppClanListener__channelCriteria", 
    "_XmppClanListener__checkForJoin", 
    "_XmppClanListener__checkForLeave", 
    "_XmppClanListener__clanAbbrev", 
    "_XmppClanListener__clanChannel", 
    "_XmppClanListener__clanDBID", 
    "_XmppClanListener__initClanChannel", 
    "_XmppClanListener__onPluginConnected", 
    "_XmppClanListener__pc_onClanInfoChanged", 
    "_XmppClanListener__pe_onClanMembersListChanged", 
    "_XmppClanListener__refreshClanMembers", 
    "_XmppClanListener__removeClanChannel", 
    "channelsStorage", 
    "clear", 
    "playerCtx", 
    "registerHandlers", 
    "unregisterHandlers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__addClanChannelToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onChannelDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Damage and Destruction, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onChannelInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__checkForJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__checkForLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__initClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__onPluginConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proto)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__pc_onClanInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__pe_onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__refreshClanMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__removeClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppClanListener.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppClanListener.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener"
}

**Additional Topics:** Events and Handlers, Clans and Team Play, Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_XmppPlugin__clanListener", 
    "_XmppPlugin__clearClanListener", 
    "_XmppPlugin__client", 
    "_XmppPlugin__connection", 
    "_XmppPlugin__contacts", 
    "_XmppPlugin__finiClientEnv", 
    "_XmppPlugin__getClanListener", 
    "_XmppPlugin__initClientEnv", 
    "_XmppPlugin__isClientInited", 
    "_XmppPlugin__logger", 
    "_XmppPlugin__messages", 
    "_XmppPlugin__nicknameResolver", 
    "clanListener", 
    "clear", 
    "client", 
    "connect", 
    "contacts", 
    "disconnect", 
    "init", 
    "isConnected", 
    "logger", 
    "messages", 
    "nicknames", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__clearClanListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__finiClientEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__getClanListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__initClientEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.clanListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.plugin.XmppPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.client

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.contacts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.logger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### messenger.proto.xmpp.plugin.XmppPlugin.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.nicknames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.plugin.XmppPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- messenger.proto.xmpp.plugin.XmppClanListener - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onMembersListChanged (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__removeClanChannel (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onChannelInited (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__addClanChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__refreshClanMembers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__pe_onClanMembersListChanged (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__pc_onClanInfoChanged (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__onPluginConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__checkForLeave (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__initClanChannel (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__checkForJoin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.requestFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.isInited (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.setMuted (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterResult (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.approveFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.setNote (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.cancelFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.removeNote (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__onSeqTaskRequested (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._processCooldown (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterItemSet (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.addIgnored (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.switch (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._checkCooldown (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.canApproveFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.getUserScope (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.renameGroup (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__makeChangeGroupsChain (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__makeRemoveItemsByGroupChain (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.removeFriend (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.removeGroup (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterItemRemoved (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleSubscriptionRequest (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.addGroup (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.removeIgnored (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.addFriend (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__us_onRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__me_onPluginConnectFailed (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.unsetMuted (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterQuery (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__onSeqsInited (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.canCancelFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__addTasks (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.getFriendshipRqs (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ContactsManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.LogHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.LogHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.LogHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.LogHandler.logger (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.LogHandler.getNames (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.LogHandler._LogHandler__handleLog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.plugin.XmppPlugin.nicknames (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__initClientEnv (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin.connect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.plugin.XmppPlugin.clanListener (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__clearClanListener (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.plugin.XmppPlugin.contacts (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__finiClientEnv (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.plugin.XmppPlugin.messages (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin.init (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.plugin.XmppPlugin.client (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_PROPERTY** -> messenger.proto.xmpp.plugin.XmppPlugin.logger (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.XmppPlugin.view (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.NicknameResolver.resolve (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.NicknameResolver.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__doCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.NicknameResolver.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.NicknameResolver.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__invokeConnectFailedEvent (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onPingTimeoutConfirmed (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelReqTokenCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__stopPing (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler.connect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleDisconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doNextLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doNextConnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleConnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__sendPing (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler.isInGameServer (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelReconnectCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doConnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleTokenError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onPingTimeout (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__loadConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__startPing (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUserActionReceived (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__setJoined (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.requestChatSessionHistory (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.leaveFromMUC (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.isInCooldown (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleMessageError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.joinToMUC (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.stopChatSession (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.startChatSession (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.sendChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._addCommonChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.createUserRoom (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__clearData (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.sendGroupChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleMessage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.MessagesManager._addSysChannelsToStorage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.unregisterHandler (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onRosterItemSet (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.sendPresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.fini (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.connect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.getConnectionState (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.isConnecting (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__cancelInboundSubsCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.connectBosh (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.isDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onRosterQuerySend (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onLog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.approveSubscription (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.getClientPresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.removeContactFromRoster (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.init (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onHandleIq (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.sendIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.sendMUCPresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.setContactToRoster (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__fireInboundSubsEvent (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onRosterResultReceived (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onRosterItemRemoved (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onHandleMsg (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onSubscriptionRequest (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.cancelSubscription (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__handleEvent (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.setClientPresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onHandlePresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__invokeInboundSubsCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.registerHandler (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.askSubscription (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.removeSubscribeTo (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.getConnectionAddress (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.login (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onHandleMsgError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.plugin.ClientDecorator.onHandlePresenceError (Runtime class dictionary)