# messenger.proto.bw.ChannelsManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw.ChannelsManager
- **Objects:** 100
- **Updated:** 2026-12-02 11:21:54

## Objects

### messenger.proto.bw.ChannelsManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/ChannelsManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_ACTIONS", 
    "CHAT_RESPONSES", 
    "CLIENT_LOG_AREA", 
    "ChannelLimitReachedError", 
    "ChannelNotFound", 
    "ChannelsManager", 
    "ChannelsStorage", 
    "ChatActionWrapper", 
    "ChatActionsListener", 
    "Event", 
    "IS_CHINA", 
    "LAZY_CHANNEL", 
    "LOG_DEBUG", 
    "MESSENGER_SCOPE", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "USER_ACTIVE_CHANNELS_LIMIT", 
    "USER_TAG", 
    "UsersStorage", 
    "absolute_import", 
    "entities", 
    "find_criteria", 
    "g_logOutput", 
    "g_messengerEvents", 
    "g_settings", 
    "getPlayerDatabaseID", 
    "limits", 
    "passCensor"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.CLIENT_LOG_AREA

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

### messenger.proto.bw.ChannelsManager.ChannelLimitReachedError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.errors.I18nError"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelNotFound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.error"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_ChannelsManager__makeMemberFromDict", 
    "_ChannelsManager__me_onUsersListReceived", 
    "_ChannelsManager__ms_onUserPreferencesUpdated", 
    "_ChannelsManager__onBroadcast", 
    "_ChannelsManager__onChannelDestroyed", 
    "_ChannelsManager__onChannelInfoUpdated", 
    "_ChannelsManager__onChannelNotExists", 
    "_ChannelsManager__onChatChannelCreated", 
    "_ChannelsManager__onCommandInCooldown", 
    "_ChannelsManager__onEnterChat", 
    "_ChannelsManager__onLeaveChat", 
    "_ChannelsManager__onMemberStatusUpdate", 
    "_ChannelsManager__onReceiveMembersDelta", 
    "_ChannelsManager__onRequestChannelMembers", 
    "_ChannelsManager__onRequestChannels", 
    "_ChannelsManager__onSelfEnterChat", 
    "_ChannelsManager__onSelfLeaveChat", 
    "_ChannelsManager__removeBattleChannels", 
    "addListeners", 
    "channelsStorage", 
    "clear", 
    "createChannel", 
    "exitFromChannel", 
    "exitFromLazyChannels", 
    "findChannels", 
    "joinToChannel", 
    "removeAllListeners", 
    "removeChannelFromClient", 
    "requestChannelMembers", 
    "sendCommand", 
    "sendMessage", 
    "setFiltersChain", 
    "switch", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__makeMemberFromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__me_onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__ms_onUserPreferencesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onBroadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Damage and Destruction, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelNotExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChatChannelCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onCommandInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onEnterChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onLeaveChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onMemberStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onReceiveMembersDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onRequestChannelMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onRequestChannels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onSelfEnterChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onSelfLeaveChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__removeBattleChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.createChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.exitFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.exitFromLazyChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.findChannels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.joinToChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.removeChannelFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.requestChannelMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID, command, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.setFiltersChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsManager.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage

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

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChatActionWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.wrappers._ChatActionData"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChatActionsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addListener", 
    "handleChatActionFailureEvent", 
    "removeAllListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChannelsManager.ChatActionsListener.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChannelsManager.ChatActionsListener.handleChatActionFailureEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChatActionsListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ChannelsManager.ChatActionsListener.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChannelsManager.ChatActionsListener.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChannelsManager.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.LAZY_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.bw.ChannelsManager.MESSENGER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor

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

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.proto.bw.ChannelsManager.PROTO_TYPE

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

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.USER_ACTIVE_CHANNELS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.USER_TAG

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

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.g_logOutput

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.bw.ChannelsManager.ChatActionsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelNotFound - **INHERITS** -> messenger.error (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager - **EXPOSES_RUNTIME_INSTANCE** -> messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.bw.ChannelsManager - **IMPORTS** -> messenger.proto.bw.find_criteria (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.CLIENT_LOG_AREA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChatActionWrapper - **INHERITS** -> messenger.proto.bw.wrappers._ChatActionData (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager - **IMPORTS** -> messenger.proto.bw.limits (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.all (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.LAZY_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager - **IMPORTS** -> messenger.proto.bw.entities (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **INHERITS** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.exitFromChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.exitFromLazyChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onRequestChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onLeaveChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.setFiltersChain (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelInfoUpdated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChatChannelCreated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onBroadcast (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__makeMemberFromDict (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onMemberStatusUpdate (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onSelfLeaveChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onEnterChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onRequestChannelMembers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelNotExists (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.sendCommand (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__removeBattleChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onChannelDestroyed (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.findChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.joinToChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onReceiveMembersDelta (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.removeChannelFromClient (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.requestChannelMembers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager._ChannelsManager__onSelfEnterChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.clear (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.createChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.switch (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.ChannelsManager.sendMessage (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager.ChannelLimitReachedError - **INHERITS** -> messenger.proto.bw.errors.I18nError (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager - **IMPORTS** -> Event (Runtime module namespace reference)