# messenger.proto.xmpp.messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.xmpp.messages
- **Objects:** 32
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/messages/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MessagesManager", 
    "absolute_import", 
    "chat_session", 
    "formatters", 
    "manager", 
    "muc", 
    "provider"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager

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

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__clearData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateGenerator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, msgType, body, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleMessageError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __, ___, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handlePresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._MessagesManager__setJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isJoined)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._addCommonChannelToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager._addSysChannelsToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.createUserRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.joinToMUC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.leaveFromMUC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.messages.MessagesManager.requestChatSessionHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.MessagesManager.sendChatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.sendGroupChatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.sendNonFriendMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

### messenger.proto.xmpp.messages.MessagesManager.sendPrivateMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.startChatSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.stopChatSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.MessagesManager.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- messenger.proto.xmpp.messages - **IMPORTS** -> messenger.proto.xmpp.messages.manager (Runtime module namespace reference)
- messenger.proto.xmpp.messages - **IMPORTS** -> messenger.proto.xmpp.messages.muc (Runtime module namespace reference)
- messenger.proto.xmpp.messages - **IMPORTS** -> messenger.proto.xmpp.messages.provider (Runtime module namespace reference)
- messenger.proto.xmpp.messages - **IMPORTS** -> messenger.proto.xmpp.messages.chat_session (Runtime module namespace reference)
- messenger.proto.xmpp.messages.MessagesManager - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUserActionReceived (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__setJoined (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.requestChatSessionHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.leaveFromMUC (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.isInCooldown (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleMessageError (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.joinToMUC (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.stopChatSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.startChatSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.sendChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._addCommonChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.createUserRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__clearData (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.sendGroupChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._MessagesManager__handleMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.MessagesManager._addSysChannelsToStorage (Runtime class dictionary)
- messenger.proto.xmpp.messages - **IMPORTS** -> messenger.proto.xmpp.messages.formatters (Runtime module namespace reference)