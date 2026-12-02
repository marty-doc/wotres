# messenger.proto.bw.ClanListener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/messenger.proto.bw.ClanListener
- **Objects:** 107
- **Updated:** 2026-12-02 11:21:54

## Objects

### messenger.proto.bw.ClanListener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/ClanListener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BWClanChannelFindCriteria", 
    "BigWorld", 
    "ChannelsStorage", 
    "ClanInfo", 
    "ClanListener", 
    "CurrentLobbyUserEntity", 
    "GAME_ONLINE_STATUS", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "SharedUserEntity", 
    "USER_TAG", 
    "UsersStorage", 
    "_INIT_STEPS", 
    "absolute_import", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "getPlayerDatabaseID", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.BWClanChannelFindCriteria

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

### messenger.proto.bw.ClanListener.BWClanChannelFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.BWClanChannelFindCriteria"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage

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

### messenger.proto.bw.ClanListener.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ChannelsStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanInfo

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

### messenger.proto.bw.ClanListener.ClanInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanInfo.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ClanListener__ce_onChannelDestroyed", 
    "_ClanListener__ce_onChannelInited", 
    "_ClanListener__ce_onMembersListChanged", 
    "_ClanListener__clearClanChannel", 
    "_ClanListener__findClanChannel", 
    "_ClanListener__initClanChannel", 
    "_ClanListener__pc_onClanInfoChanged", 
    "_ClanListener__pe_onClanMembersListChanged", 
    "_ClanListener__refreshClanMembers", 
    "channelsStorage", 
    "playerCtx", 
    "start", 
    "stop", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onChannelDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onChannelInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__clearClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__findClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__initClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__pc_onClanInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__pe_onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener._ClanListener__refreshClanMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.ClanListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.ClanListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getGuiType", 
    "getTags", 
    "isCurrentPlayer", 
    "isOnline"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS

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

### messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.addBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.removeBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.bw.ClanListener.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.MessengerStorageDescriptor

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

### messenger.proto.bw.ClanListener.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage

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

### messenger.proto.bw.ClanListener.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.SharedUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.SharedUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.SharedUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.SharedUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.SharedUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.USER_TAG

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

### messenger.proto.bw.ClanListener.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw.ClanListener.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage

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

### messenger.proto.bw.ClanListener.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._INIT_STEPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CLAN_INFO_RECEIVED", 
    "LIST_INITED", 
    "MEMBERS_LIST_RECEIVED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.g_playerEvents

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

### messenger.proto.bw.ClanListener.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

## Relationships

- messenger.proto.bw.ClanListener._INIT_STEPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.bw.ClanListener.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ChannelsStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- messenger.proto.bw.ClanListener.SharedUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.bw.ClanListener.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw.ClanListener.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.bw.ClanListener.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.bw.ClanListener.BWClanChannelFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.bw.ClanListener.BWClanChannelFindCriteria - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.BWClanChannelFindCriteria.filter (Runtime class dictionary)
- messenger.proto.bw.ClanListener.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.getTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.proto.bw.ClanListener.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.CurrentLobbyUserEntity.getGuiType (Runtime class dictionary)
- messenger.proto.bw.ClanListener.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw.ClanListener.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.all (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.bw.ClanListener.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.ClanInfo - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanInfo - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanInfo - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanInfo.update (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__initClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener.stop (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__pc_onClanInfoChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__clearClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onMembersListChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__findClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__refreshClanMembers (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener.start (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__ce_onChannelInited (Runtime class dictionary)
- messenger.proto.bw.ClanListener.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.ClanListener._ClanListener__pe_onClanMembersListChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **IMPORTS** -> BigWorld (Runtime module namespace reference)