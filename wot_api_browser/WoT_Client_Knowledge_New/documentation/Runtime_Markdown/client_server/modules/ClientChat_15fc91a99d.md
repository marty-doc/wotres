# ClientChat

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/ClientChat
- **Objects:** 81
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientChat

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/ClientChat.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_ACTIONS", 
    "CHAT_COMMANDS", 
    "CHAT_RESPONSES", 
    "ChatCommandError", 
    "ChatCommandInCooldown", 
    "ChatError", 
    "ClientChat", 
    "Event", 
    "INVITE_TYPES", 
    "IS_CLIENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SYS_MESSAGE_TYPE", 
    "SequenceIDGenerator", 
    "USER_SEARCH_MODE", 
    "absolute_import", 
    "buildChatActionData", 
    "chat_shared", 
    "deque", 
    "isCommandMessage", 
    "parseCommandMessage", 
    "pickle", 
    "time", 
    "tm", 
    "zlib"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ChatCommandError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### ClientChat.ChatCommandError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ChatCommandError"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### ClientChat.ChatCommandInCooldown

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ChatError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChatError__get_message", 
    "_getMessage", 
    "message", 
    "messageArgs", 
    "response"
  ], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ChatError._ChatError__get_message

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ChatError"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ChatError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ChatError"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ChatError.message

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ChatError.messageArgs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ChatError.response

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.ChatError"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_ClientChat__actionHandlers", 
    "_ClientChat__baseChannelChatCommand", 
    "_ClientChat__baseChatCommand", 
    "_ClientChat__baseInviteCommand", 
    "_ClientChat__dataProcessors", 
    "_ClientChat__dataTimeProcessor", 
    "_ClientChat__getChatActionCallbacks", 
    "_ClientChat__inviteDataTimeProcessor", 
    "_ClientChat__onReceiveInvite", 
    "_ClientChat__receiveStreamedData", 
    "_ClientChat__systemMessageTimeProcessor", 
    "_processChatError", 
    "acceptPrebattleInvite", 
    "acquireRequestID", 
    "addFriend", 
    "addIgnored", 
    "broadcast", 
    "createBarterInvite", 
    "createChatChannel", 
    "createPrebattleInvite", 
    "createPrivate", 
    "destroyChatChannel", 
    "enterChat", 
    "findChatChannels", 
    "findUsers", 
    "getActiveInvites", 
    "getArchiveInvites", 
    "getChannelInfoById", 
    "leaveChat", 
    "logVivoxLogin", 
    "onChatAction", 
    "onChatActionFailure", 
    "rejectInvite", 
    "removeFriend", 
    "removeIgnored", 
    "requestChatChannelMembers", 
    "requestChatChannelMembersCount", 
    "requestFriendStatus", 
    "requestLastSysMessages", 
    "requestSystemChatChannels", 
    "requestUsersRoster", 
    "requestVOIPCredentials", 
    "sendChannelChatCommand", 
    "setChatActionsCallbacks", 
    "subscribeChatAction", 
    "unsubscribeChatAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat._ClientChat__baseChannelChatCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat._ClientChat__baseChatCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat._ClientChat__baseInviteCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### ClientChat.ClientChat._ClientChat__dataTimeProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### ClientChat.ClientChat._ClientChat__getChatActionCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, channelId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### ClientChat.ClientChat._ClientChat__inviteDataTimeProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Platform and System Integration

### ClientChat.ClientChat._ClientChat__onReceiveInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatActionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### ClientChat.ClientChat._ClientChat__receiveStreamedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, streamID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat._ClientChat__systemMessageTimeProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat._processChatError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### ClientChat.ClientChat.acceptPrebattleInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### ClientChat.ClientChat.acquireRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### ClientChat.ClientChat.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, friendID, friendName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### ClientChat.ClientChat.addIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ignoredID, ignoredName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelId, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.createBarterInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### ClientChat.ClientChat.createChatChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.createPrebattleInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### ClientChat.ClientChat.createPrivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, friendID, friendName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.destroyChatChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.enterChat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.findChatChannels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.findUsers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.getActiveInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### ClientChat.ClientChat.getArchiveInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, File System and Packages

### ClientChat.ClientChat.getChannelInfoById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.leaveChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.logVivoxLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.onChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatActionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.onChatActionFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.rejectInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### ClientChat.ClientChat.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, friendID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### ClientChat.ClientChat.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ignoredID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.requestChatChannelMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### ClientChat.ClientChat.requestChatChannelMembersCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### ClientChat.ClientChat.requestFriendStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Missions and Objectives

### ClientChat.ClientChat.requestLastSysMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### ClientChat.ClientChat.requestSystemChatChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Social Features and Communication

### ClientChat.ClientChat.requestUsersRoster

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Missions and Objectives, Social Features and Communication

### ClientChat.ClientChat.requestVOIPCredentials

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### ClientChat.ClientChat.sendChannelChatCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.ClientChat.setChatActionsCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callbacks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### ClientChat.ClientChat.subscribeChatAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### ClientChat.ClientChat.unsubscribeChatAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.ClientChat"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### ClientChat.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### ClientChat.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### ClientChat.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.SequenceIDGenerator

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientChat.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.USER_SEARCH_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "OFFLINE", 
    "ONLINE"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### ClientChat.buildChatActionData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientChat.deque"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.isCommandMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientChat.parseCommandMessage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- ClientChat.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.extend (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.appendleft (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.popleft (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.pop (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.remove (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.append (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.reverse (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.count (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.rotate (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.clear (Runtime class dictionary)
- ClientChat.deque - **DECLARES_METHOD** -> ClientChat.deque.extendleft (Runtime class dictionary)
- ClientChat.ChatCommandInCooldown - **INHERITS** -> chat_shared.ChatCommandError (Runtime class __bases__)
- ClientChat.ChatCommandError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- ClientChat.ChatCommandError - **DECLARES_METHOD** -> ClientChat.ChatCommandError._getMessage (Runtime class dictionary)
- ClientChat.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientChat.SequenceIDGenerator - **DECLARES_PROPERTY** -> ClientChat.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- ClientChat.SequenceIDGenerator - **DECLARES_METHOD** -> ClientChat.SequenceIDGenerator.max (Runtime class dictionary)
- ClientChat.SequenceIDGenerator - **DECLARES_METHOD** -> ClientChat.SequenceIDGenerator.clear (Runtime class dictionary)
- ClientChat.SequenceIDGenerator - **DECLARES_METHOD** -> ClientChat.SequenceIDGenerator.next (Runtime class dictionary)
- ClientChat.SequenceIDGenerator - **DECLARES_PROPERTY** -> ClientChat.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- ClientChat.ClientChat - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.requestLastSysMessages (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.getArchiveInvites (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.findChatChannels (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.setChatActionsCallbacks (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.leaveChat (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__systemMessageTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__dataTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.requestChatChannelMembers (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.createPrebattleInvite (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__receiveStreamedData (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.requestSystemChatChannels (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.requestVOIPCredentials (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.requestFriendStatus (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.addIgnored (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.getActiveInvites (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.requestChatChannelMembersCount (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.sendChannelChatCommand (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.acceptPrebattleInvite (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.findUsers (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._processChatError (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.rejectInvite (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.createPrivate (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.removeFriend (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__baseChannelChatCommand (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.destroyChatChannel (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.onChatActionFailure (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.enterChat (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.onChatAction (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__baseInviteCommand (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.createBarterInvite (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.subscribeChatAction (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.broadcast (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.removeIgnored (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.addFriend (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.createChatChannel (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.acquireRequestID (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__onReceiveInvite (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__baseChatCommand (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.logVivoxLogin (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__getChatActionCallbacks (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.requestUsersRoster (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat._ClientChat__inviteDataTimeProcessor (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.getChannelInfoById (Runtime class dictionary)
- ClientChat.ClientChat - **DECLARES_METHOD** -> ClientChat.ClientChat.unsubscribeChatAction (Runtime class dictionary)
- ClientChat - **IMPORTS** -> chat_shared (Runtime module namespace reference)
- ClientChat - **IMPORTS** -> zlib (Runtime module namespace reference)
- ClientChat - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- ClientChat - **IMPORTS** -> time (Runtime module namespace reference)
- ClientChat.ChatError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- ClientChat.ChatError - **DECLARES_METHOD** -> ClientChat.ChatError._getMessage (Runtime class dictionary)
- ClientChat.ChatError - **DECLARES_METHOD** -> ClientChat.ChatError._ChatError__get_message (Runtime class dictionary)
- ClientChat.ChatError - **DECLARES_PROPERTY** -> ClientChat.ChatError.message (Runtime property descriptor)
- ClientChat.ChatError - **DECLARES_PROPERTY** -> ClientChat.ChatError.response (Runtime property descriptor)
- ClientChat.ChatError - **DECLARES_PROPERTY** -> ClientChat.ChatError.messageArgs (Runtime property descriptor)
- ClientChat - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- ClientChat - **IMPORTS** -> Event (Runtime module namespace reference)
- ClientChat - **IMPORTS** -> BigWorld (Runtime module namespace reference)