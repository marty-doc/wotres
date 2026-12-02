# messenger.proto.xmpp.messages.chat_session

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.xmpp.messages.chat_session
- **Objects:** 106
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.messages.chat_session

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/messages/chat_session.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BAN_REASON", 
    "BigWorld", 
    "CLIENT_ACTION_ID", 
    "ChannelsStorage", 
    "ChatMessage", 
    "ChatProvider", 
    "ChatSessionHistoryRequester", 
    "ChatSessionsProvider", 
    "ClientHolder", 
    "IGameSessionController", 
    "IQ_TYPE", 
    "MESSAGE_TYPE", 
    "MessengerStorageDescriptor", 
    "PRESENCE", 
    "PROTO_TYPE", 
    "R", 
    "SystemMessages", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "XmppCooldownManager", 
    "_HISTORY_RQ_STATE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "chat_ext", 
    "dependency", 
    "entities", 
    "errors", 
    "g_messengerEvents", 
    "g_settings", 
    "jid_entity", 
    "logging", 
    "operator", 
    "time", 
    "utils"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.BAN_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COUNTRY", 
    "OTHER", 
    "PARENTAL_CONTROL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.CLIENT_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatMessage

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

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatMessage.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatMessage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_addChannel", 
    "_getChannelsIterator", 
    "_removeChannel", 
    "_repeatMessage", 
    "_searchChannel", 
    "addMessage", 
    "channelsStorage", 
    "clear", 
    "getChannelByJID", 
    "getChannelByName", 
    "handleIQ", 
    "handlePresence", 
    "hasChannel", 
    "playerCtx", 
    "release", 
    "restore", 
    "sendMessage", 
    "setUserAction", 
    "suspend", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider._addChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider._getChannelsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider._removeChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider._repeatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, body, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider._searchChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.getChannelByJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.getChannelByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.hasChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### messenger.proto.xmpp.messages.chat_session.ChatProvider.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.setUserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatProvider.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ChatSessionHistoryRequester__callback", 
    "_ChatSessionHistoryRequester__doNextRequest", 
    "_ChatSessionHistoryRequester__setChannelHistory", 
    "addHistory", 
    "cancel", 
    "channelsStorage", 
    "clear", 
    "handleIQ", 
    "release", 
    "request", 
    "suspend"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__callback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__doNextRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__setChannelHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.addHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_ChatSessionsProvider__addSession", 
    "_ChatSessionsProvider__gameSession", 
    "_ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText", 
    "_ChatSessionsProvider__getPrivateMessagesForbiddenText", 
    "_ChatSessionsProvider__historyRQ", 
    "_ChatSessionsProvider__removeSession", 
    "_repeatMessage", 
    "_searchChannel", 
    "addMessage", 
    "clear", 
    "handleIQ", 
    "release", 
    "requestHistory", 
    "restore", 
    "sendNonFriendMessagesRestrictedNotification", 
    "sendPrivateMessagesRestrictedNotification", 
    "setContactPresence", 
    "setUserAction", 
    "startSession", 
    "stopSession", 
    "suspend"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.provider.ChatProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__addSession

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__getPrivateMessagesForbiddenText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__removeSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, session)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._repeatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, body, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._searchChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.requestHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.sendNonFriendMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.sendPrivateMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.setContactPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.setUserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.startSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.stopSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ClientHolder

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ClientHolder._clearClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ClientHolder._client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ClientHolder._setClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.ClientHolder.client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.messages.chat_session.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.IQ_TYPE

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

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.MESSAGE_TYPE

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

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.proto.xmpp.messages.chat_session.PRESENCE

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

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### messenger.proto.xmpp.messages.chat_session.USER_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.USER_TAG"
}

### messenger.proto.xmpp.messages.chat_session.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.USER_TAG"
}

### messenger.proto.xmpp.messages.chat_session.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.XmppCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.XmppCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.XmppCooldownManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session.XmppCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.chat_session.XmppCooldownManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session._HISTORY_RQ_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "COOLDOWN", 
    "FREE", 
    "RESULT", 
    "UNAVAILABLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.chat_session._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- messenger.proto.xmpp.messages.chat_session.XmppCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.XmppCooldownManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.XmppCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.XmppCooldownManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.XmppCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ClientHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.PRESENCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatMessage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatMessage.isHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> gui.shared.utils (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session._HISTORY_RQ_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.sessionDuration (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.getKickAtTime (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.isParentControlActive (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.battlesCount (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.lastBanMsg (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session.IGameSessionController - **DECLARES_PROPERTY** -> messenger.proto.xmpp.messages.chat_session.IGameSessionController.isAdult (Runtime property descriptor)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> operator (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.addHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__callback (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.request (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__doNextRequest (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.cancel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionHistoryRequester._ChatSessionHistoryRequester__setChannelHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.BAN_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> logging (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session.MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> messenger.proto.xmpp.jid (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.hasChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.getChannelByName (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.getChannelByJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider._getChannelsIterator (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider._removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatProvider._addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> time (Runtime module namespace reference)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **INHERITS** -> messenger.proto.xmpp.messages.provider.ChatProvider (Runtime class __bases__)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__addSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__removeSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.startSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.stopSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.setContactPresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.requestHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.chat_session.ChatSessionsProvider._ChatSessionsProvider__getPrivateMessagesForbiddenText (Runtime class dictionary)
- messenger.proto.xmpp.messages.chat_session - **IMPORTS** -> BigWorld (Runtime module namespace reference)