# messenger.storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.storage
- **Objects:** 82
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/storage/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ChannelsStorage", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "ShownMessagesStorage", 
    "StorageDecorator", 
    "StorageLocalCache", 
    "UsersStorage", 
    "absolute_import", 
    "descriptor", 
    "local_cache", 
    "shown_messages_storage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage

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

### messenger.storage.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ChannelsStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.MessengerStorageDescriptor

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

### messenger.storage.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.storage.PlayerCtxStorage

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

### messenger.storage.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.ShownMessagesStorage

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

**Additional Topics:** Social Features and Communication

### messenger.storage.ShownMessagesStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ShownMessagesStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ShownMessagesStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ShownMessagesStorage.getMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.ShownMessagesStorage.setMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID, messageIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.ShownMessagesStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.StorageDecorator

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

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.storage.StorageDecorator._StorageDecorator__onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.storage.StorageDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.storage.StorageDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.storage.StorageDecorator.restoreFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### messenger.storage.StorageDecorator.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.storage.StorageLocalCache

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

**Additional Topics:** Social Features and Communication

### messenger.storage.StorageLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.StorageLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.StorageLocalCache.addRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.StorageLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.StorageLocalCache.popRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage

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

### messenger.storage.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.storage.StorageLocalCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- messenger.storage.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.StorageLocalCache.clear (Runtime class dictionary)
- messenger.storage.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.StorageLocalCache.popRecord (Runtime class dictionary)
- messenger.storage.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.StorageLocalCache._getCache (Runtime class dictionary)
- messenger.storage.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.StorageLocalCache._setCache (Runtime class dictionary)
- messenger.storage.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.StorageLocalCache.addRecord (Runtime class dictionary)
- messenger.storage.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.storage.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.storage.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.ShownMessagesStorage._setCachedData (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.ShownMessagesStorage.clear (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.ShownMessagesStorage.setMessages (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.ShownMessagesStorage.getMessages (Runtime class dictionary)
- messenger.storage.ShownMessagesStorage - **DECLARES_METHOD** -> messenger.storage.ShownMessagesStorage._getCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getGroups (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.reduce (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.all (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getUser (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.removeUser (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getCount (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.removeTags (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.setUser (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.addUser (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.clear (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getList (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.switch (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.storage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage.clear (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage.all (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.storage.ChannelsStorage - **DECLARES_METHOD** -> messenger.storage.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.storage.StorageDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.StorageDecorator._StorageDecorator__onRead (Runtime class dictionary)
- messenger.storage.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.StorageDecorator.clear (Runtime class dictionary)
- messenger.storage.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.StorageDecorator.restoreFromCache (Runtime class dictionary)
- messenger.storage.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.StorageDecorator.init (Runtime class dictionary)
- messenger.storage.StorageDecorator - **DECLARES_METHOD** -> messenger.storage.StorageDecorator.switch (Runtime class dictionary)
- messenger.storage - **IMPORTS** -> messenger.storage.local_cache (Runtime module namespace reference)
- messenger.storage - **IMPORTS** -> messenger.storage.shown_messages_storage (Runtime module namespace reference)
- messenger.storage - **IMPORTS** -> messenger.storage.descriptor (Runtime module namespace reference)