# messenger.proto.xmpp.messages.provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.messages.provider
- **Objects:** 92
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.messages.provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/messages/provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ChannelsStorage", 
    "ChatProvider", 
    "ClientHolder", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "UsersStorage", 
    "XMPPChannelByJIDFindCriteria", 
    "XMPPChannelByNameFindCriteria", 
    "absolute_import", 
    "chat_ext", 
    "createChatBanError", 
    "find_criteria", 
    "g_messengerEvents"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage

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

### messenger.proto.xmpp.messages.provider.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider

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

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider._addChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider._getChannelsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider._removeChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider._repeatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, body, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider._searchChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.hasChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### messenger.proto.xmpp.messages.provider.ChatProvider.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.setUserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ChatProvider.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.ClientHolder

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

### messenger.proto.xmpp.messages.provider.ClientHolder._clearClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.provider.ClientHolder._client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.provider.ClientHolder._setClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.provider.ClientHolder.client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor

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

### messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage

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

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage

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

### messenger.proto.xmpp.messages.provider.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.provider.createChatBanError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (banInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.messages.provider.ChatProvider - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.hasChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByName (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.getChannelByJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider._getChannelsIterator (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider._removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChatProvider._addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ClientHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider - **IMPORTS** -> messenger.proto.xmpp.find_criteria (Runtime module namespace reference)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.XMPPChannelByJIDFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.messages.provider - **IMPORTS** -> messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.provider.XMPPChannelByNameFindCriteria.filter (Runtime class dictionary)