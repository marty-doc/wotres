# messenger.proto.xmpp.messages.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.xmpp.messages.manager
- **Objects:** 110
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.messages.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/messages/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ACTION_RESULT", 
    "CLIENT_ACTION_ID", 
    "ChannelsStorage", 
    "ChatCoolDownError", 
    "ChatSessionsProvider", 
    "ClientEventsHandler", 
    "MESSAGE_TYPE", 
    "MESSAGE_TYPE_TO_ATTR", 
    "MUCProvider", 
    "MessageLimits", 
    "MessagesManager", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "QUERY_SIGN", 
    "USER_TAG", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XmppCooldownManager", 
    "_EVENT", 
    "_REQUIRED_USER_TAGS", 
    "absolute_import", 
    "chat_ext", 
    "createServerActionMessageError", 
    "entities", 
    "find_criteria", 
    "g_messengerEvents", 
    "g_settings", 
    "jid_entity", 
    "xmpp_query"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ACTION_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ADD_TO_STORAGE", 
    "DO_NOTHING", 
    "LAZY_JOIN", 
    "LAZY_LEAVE", 
    "REMOVE_FROM_STORAGE", 
    "SHOW_ROOM"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.CLIENT_ACTION_ID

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

### messenger.proto.xmpp.messages.manager.ChannelsStorage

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

### messenger.proto.xmpp.messages.manager.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatCoolDownError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientActionError"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatCoolDownError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatCoolDownError"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider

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

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__addSession

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__getPrivateMessagesForbiddenText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__removeSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, session)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._repeatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, body, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider._searchChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.requestHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.sendNonFriendMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.sendPrivateMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.setContactPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.setUserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.startSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.stopSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ChatSessionsProvider.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ChatSessionsProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ClientEventsHandler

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ClientEventsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ClientEventsHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.manager.ClientEventsHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MESSAGE_TYPE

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

### messenger.proto.xmpp.messages.manager.MUCProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_MUCProvider__actions", 
    "_MUCProvider__addMember", 
    "_MUCProvider__filterActions", 
    "_MUCProvider__isAccountInited", 
    "_MUCProvider__removeMember", 
    "_searchChannel", 
    "addMessage", 
    "clear", 
    "createJoinAction", 
    "createLeaveAction", 
    "createRoom", 
    "handleIQ", 
    "handlePresence", 
    "handlePresenceError", 
    "joinToRoom", 
    "leaveFromRoom", 
    "release", 
    "restore", 
    "suspend"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.provider.ChatProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__addMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, dbID, nickname, presence, mucInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__filterActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__removeMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, dbID, nickname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider._searchChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.createJoinAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.createLeaveAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.createRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.handlePresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.joinToRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.leaveFromRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomJID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.release

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MUCProvider.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### messenger.proto.xmpp.messages.manager.MUCProvider.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MUCProvider"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessageLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoLimits"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessageLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessageLimits"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessageLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessageLimits"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessageLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessageLimits"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager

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

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__clearData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateGenerator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, msgType, body, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleMessageError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __, ___, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handlePresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__setJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isJoined)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._addCommonChannelToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager._addSysChannelsToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.createUserRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.joinToMUC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.leaveFromMUC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.messages.manager.MessagesManager.requestChatSessionHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.messages.manager.MessagesManager.sendChatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.sendGroupChatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.sendNonFriendMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

### messenger.proto.xmpp.messages.manager.MessagesManager.sendPrivateMessagesRestrictedNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.startChatSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.stopChatSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.MessagesManager.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessagesManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor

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

### messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.proto.xmpp.messages.manager.PROTO_TYPE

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

### messenger.proto.xmpp.messages.manager.QUERY_SIGN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_NAME", 
    "DATABASE_ID", 
    "GROUP_NAME", 
    "NOTE_TEXT", 
    "OPT_GROUP_NAME", 
    "SHADOW_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.USER_TAG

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

### messenger.proto.xmpp.messages.manager.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.XMPP_MUC_CHANNEL_TYPE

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

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.XmppCooldownManager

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

### messenger.proto.xmpp.messages.manager.XmppCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.XmppCooldownManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.XmppCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.XmppCooldownManager"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager._EVENT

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.messages.manager.createServerActionMessageError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionID, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.xmpp.messages.manager.xmpp_query

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "messenger.proto.xmpp.decorators.local_query"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.xmpp.messages.manager.xmpp_query._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.manager.xmpp_query"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

## Relationships

- messenger.proto.xmpp.messages.manager.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessageLimits - **INHERITS** -> messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MessageLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessageLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessageLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessageLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessageLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessageLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **INHERITS** -> messenger.proto.xmpp.messages.provider.ChatProvider (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.leaveFromRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__addMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.createRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.createJoinAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__filterActions (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.joinToRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider._MUCProvider__removeMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.createLeaveAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MUCProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatCoolDownError - **INHERITS** -> messenger.proto.shared_errors.ClientActionError (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ChatCoolDownError - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatCoolDownError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager - **IMPORTS** -> messenger.proto.xmpp.find_criteria (Runtime module namespace reference)
- messenger.proto.xmpp.messages.manager - **IMPORTS** -> messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.messages.manager.MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ClientEventsHandler - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.XmppCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.XmppCooldownManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.XmppCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.XmppCooldownManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.XmppCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.XMPP_MUC_CHANNEL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.QUERY_SIGN - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager._EVENT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager - **IMPORTS** -> messenger.proto.xmpp.jid (Runtime module namespace reference)
- messenger.proto.xmpp.messages.manager - **IMPORTS** -> messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.messages.manager.MessagesManager - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUserActionReceived (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__setJoined (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.requestChatSessionHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.leaveFromMUC (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.isInCooldown (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleMessageError (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.joinToMUC (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.stopChatSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.startChatSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.sendChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._addCommonChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.createUserRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__clearData (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.sendGroupChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._MessagesManager__handleMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.MessagesManager - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.MessagesManager._addSysChannelsToStorage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **INHERITS** -> messenger.proto.xmpp.messages.provider.ChatProvider (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__addSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__getNonFriendPrivateMessagesForbiddenText (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__removeSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.startSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.stopSession (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.setContactPresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.requestHistory (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ChatSessionsProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.ChatSessionsProvider._ChatSessionsProvider__getPrivateMessagesForbiddenText (Runtime class dictionary)
- messenger.proto.xmpp.messages.manager.ACTION_RESULT - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.xmpp_query - **INHERITS** -> messenger.proto.xmpp.decorators.local_query (Runtime class __bases__)
- messenger.proto.xmpp.messages.manager.xmpp_query - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.manager.xmpp_query._validate (Runtime class dictionary)