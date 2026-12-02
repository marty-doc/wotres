# messenger.storage.descriptor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.storage.descriptor
- **Objects:** 89
- **Updated:** 2026-12-02 11:22:04

## Objects

### messenger.storage.descriptor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/storage/descriptor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ChannelsStorage", 
    "Generic", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "ShownMessagesStorage", 
    "StorageDecorator", 
    "StorageLocalCache", 
    "UsersStorage", 
    "_STORAGE", 
    "_StorageType", 
    "absolute_import", 
    "error", 
    "getPlayerDatabaseID", 
    "getPlayerName", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage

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

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ChannelsStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.Generic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.MessengerStorageDescriptor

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

### messenger.storage.descriptor.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage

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

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ShownMessagesStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ShownMessagesStorage__channelShownMessageIDs", 
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "getMessages", 
    "setMessages"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ShownMessagesStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ShownMessagesStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ShownMessagesStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ShownMessagesStorage.getMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.ShownMessagesStorage.setMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID, messageIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.ShownMessagesStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_StorageDecorator__onRead", 
    "clear", 
    "init", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageDecorator._StorageDecorator__onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageDecorator.restoreFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases, XML and Game Configuration

### messenger.storage.descriptor.StorageDecorator.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_cache", 
    "_getCache", 
    "_setCache", 
    "addRecord", 
    "clear", 
    "popRecord"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageLocalCache.addRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.StorageLocalCache.popRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.StorageLocalCache"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage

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

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.descriptor.UsersStorage"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor._StorageType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.error

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.getPlayerName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.descriptor.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication, XML and Game Configuration

## Relationships

- messenger.storage.descriptor.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.storage.descriptor.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.storage.descriptor.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.descriptor.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ShownMessagesStorage._setCachedData (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ShownMessagesStorage.clear (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ShownMessagesStorage.setMessages (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ShownMessagesStorage.getMessages (Runtime class dictionary)
- messenger.storage.descriptor.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ShownMessagesStorage._getCachedData (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.storage.descriptor.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.storage.descriptor - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger.storage.descriptor.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage.clear (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage.all (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.storage.descriptor.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.reduce (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.all (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getUser (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.removeUser (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getCount (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.removeTags (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.setUser (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.addUser (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.clear (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getList (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.switch (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.storage.descriptor.UsersStorage - **DECLARES_METHOD** -> messenger.storage.descriptor.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.storage.descriptor.Generic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.descriptor.StorageDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.descriptor.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageDecorator._StorageDecorator__onRead (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageDecorator.clear (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageDecorator.restoreFromCache (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageDecorator.init (Runtime class dictionary)
- messenger.storage.descriptor.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageDecorator.switch (Runtime class dictionary)
- messenger.storage.descriptor.error - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- messenger.storage.descriptor.StorageLocalCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- messenger.storage.descriptor.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageLocalCache.clear (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageLocalCache.popRecord (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageLocalCache._getCache (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageLocalCache._setCache (Runtime class dictionary)
- messenger.storage.descriptor.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.descriptor.StorageLocalCache.addRecord (Runtime class dictionary)