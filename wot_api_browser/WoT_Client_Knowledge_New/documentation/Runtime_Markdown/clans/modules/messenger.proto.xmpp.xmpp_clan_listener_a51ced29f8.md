# messenger.proto.xmpp.xmpp_clan_listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/messenger.proto.xmpp.xmpp_clan_listener
- **Objects:** 125
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.proto.xmpp.xmpp_clan_listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/xmpp_clan_listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "ChannelsStorage", 
    "ClanInfo", 
    "ClientHolder", 
    "GAME_ONLINE_STATUS", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "PlayerCtxStorage", 
    "USER_TAG", 
    "UsersStorage", 
    "XMPPUserEntity", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XmppClanChannelCriteria", 
    "XmppClanListener", 
    "absolute_import", 
    "entities", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_settings", 
    "getPlayerDatabaseID", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._clearClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._setClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.ClientHolder.client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IN_CLAN_CHAT", 
    "IN_SEARCH", 
    "ONLINE", 
    "UNDEFINED", 
    "addBit", 
    "removeBit", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.addBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.removeBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PROTO_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_gos", 
    "_item", 
    "clear", 
    "getClientInfo", 
    "getGOS", 
    "getGroups", 
    "getItem", 
    "getItemType", 
    "getJID", 
    "getPersistentState", 
    "getProtoType", 
    "getResourceID", 
    "getSubscription", 
    "getTags", 
    "isOnline", 
    "removeTags", 
    "setPersistentState", 
    "setSharedProps", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getClientInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getPersistentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getResourceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.removeTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.setPersistentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.setSharedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.xmpp.xmpp_clan_listener.XMPP_MUC_CHANNEL_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__addClanChannelToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onChannelDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onChannelInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__checkForJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__checkForLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__initClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__onPluginConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proto)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__pc_onClanInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__pe_onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__refreshClanMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__removeClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.xmpp_clan_listener.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

## Relationships

- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPP_MUC_CHANNEL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.setPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getJID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getItem (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getResourceID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getSubscription (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getProtoType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.getPersistentState (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XMPPUserEntity.setSharedProps (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.ClanInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClanInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.ClanInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.ClanInfo.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener - **IMPORTS** -> messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.xmpp_clan_listener - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onMembersListChanged (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__removeClanChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__ce_onChannelInited (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__addClanChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__refreshClanMembers (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__pe_onClanMembersListChanged (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__pc_onClanInfoChanged (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__onPluginConnected (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__checkForLeave (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__initClanChannel (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanListener._XmppClanListener__checkForJoin (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_clan_listener.XmppClanChannelCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_clan_listener - **IMPORTS** -> BigWorld (Runtime module namespace reference)