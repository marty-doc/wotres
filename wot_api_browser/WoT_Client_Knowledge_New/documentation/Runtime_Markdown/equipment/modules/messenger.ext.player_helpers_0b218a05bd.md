# messenger.ext.player_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.ext.player_helpers
- **Objects:** 95
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.ext.player_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/ext/player_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "ClanInfo", 
    "CurrentLobbyUserEntity", 
    "CurrentPlayerHelper", 
    "IItemsCache", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "USER_TAG", 
    "UsersStorage", 
    "_CLAN_INFO_ABBREV_INDEX", 
    "_CLAN_INFO_ROLE_INDEX", 
    "_getInfo4AccountPlayer", 
    "_getInfo4AvatarPlayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getAvatarSessionID", 
    "getPlayerDatabaseID", 
    "getPlayerName", 
    "isCurrentPlayer", 
    "logging"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.ClanInfo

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

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.ClanInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.ClanInfo.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.ClanInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.CurrentLobbyUserEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.ext.player_helpers.CurrentLobbyUserEntity.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.ext.player_helpers.CurrentLobbyUserEntity.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.ext.player_helpers.CurrentLobbyUserEntity.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.ext.player_helpers.CurrentLobbyUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentLobbyUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CurrentPlayerHelper__setAccountAttrs", 
    "_CurrentPlayerHelper__setClanInfo", 
    "clear", 
    "initCachedData", 
    "initPersonalAccount", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onAvatarShowGUI", 
    "onDisconnected", 
    "playerCtx", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper._CurrentPlayerHelper__setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper._CurrentPlayerHelper__setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper.initCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper.initPersonalAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper.onAvatarShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.ext.player_helpers.CurrentPlayerHelper.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication, Vehicles

### messenger.ext.player_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.ext.player_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.ext.player_helpers.MessengerStorageDescriptor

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

### messenger.ext.player_helpers.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.ext.player_helpers.PlayerCtxStorage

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

### messenger.ext.player_helpers.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.USER_TAG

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

### messenger.ext.player_helpers.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage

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

### messenger.ext.player_helpers.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.ext.player_helpers.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.player_helpers.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers._CLAN_INFO_ABBREV_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers._CLAN_INFO_ROLE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.player_helpers._getInfo4AccountPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers._getInfo4AvatarPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.ext.player_helpers._logger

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.ext.player_helpers.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.ext.player_helpers.getAvatarSessionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.ext.player_helpers.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.getPlayerName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.ext.player_helpers.isCurrentPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.ext.player_helpers.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.ext.player_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- messenger.ext.player_helpers.IItemsCache - **DECLARES_PROPERTY** -> messenger.ext.player_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- messenger.ext.player_helpers.IItemsCache - **DECLARES_PROPERTY** -> messenger.ext.player_helpers.IItemsCache.items (Runtime property descriptor)
- messenger.ext.player_helpers.IItemsCache - **DECLARES_PROPERTY** -> messenger.ext.player_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- messenger.ext.player_helpers.IItemsCache - **DECLARES_METHOD** -> messenger.ext.player_helpers.IItemsCache.update (Runtime class dictionary)
- messenger.ext.player_helpers.IItemsCache - **DECLARES_METHOD** -> messenger.ext.player_helpers.IItemsCache.fini (Runtime class dictionary)
- messenger.ext.player_helpers.IItemsCache - **DECLARES_METHOD** -> messenger.ext.player_helpers.IItemsCache.init (Runtime class dictionary)
- messenger.ext.player_helpers.IItemsCache - **DECLARES_METHOD** -> messenger.ext.player_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- messenger.ext.player_helpers.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.player_helpers.USER_TAG - **DECLARES_METHOD** -> messenger.ext.player_helpers.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.ext.player_helpers.USER_TAG - **DECLARES_METHOD** -> messenger.ext.player_helpers.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.ext.player_helpers.USER_TAG - **DECLARES_METHOD** -> messenger.ext.player_helpers.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.ext.player_helpers.USER_TAG - **DECLARES_METHOD** -> messenger.ext.player_helpers.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentLobbyUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.ext.player_helpers.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentLobbyUserEntity.getTags (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentLobbyUserEntity.isOnline (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentLobbyUserEntity.isCurrentPlayer (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentLobbyUserEntity - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentLobbyUserEntity.getGuiType (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.player_helpers.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentPlayerHelper._CurrentPlayerHelper__setClanInfo (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentPlayerHelper.clear (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentPlayerHelper.initCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentPlayerHelper.onAvatarShowGUI (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentPlayerHelper.onAvatarBecomePlayer (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentPlayerHelper.onDisconnected (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentPlayerHelper._CurrentPlayerHelper__setAccountAttrs (Runtime class dictionary)
- messenger.ext.player_helpers.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.ext.player_helpers.CurrentPlayerHelper.initPersonalAccount (Runtime class dictionary)
- messenger.ext.player_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- messenger.ext.player_helpers.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.ext.player_helpers.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.ext.player_helpers.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.reduce (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.all (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getUser (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.removeUser (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getCount (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.removeTags (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.setUser (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.addUser (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.clear (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getList (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.switch (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.ext.player_helpers.UsersStorage - **DECLARES_METHOD** -> messenger.ext.player_helpers.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.ext.player_helpers.ClanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.player_helpers.ClanInfo - **DECLARES_METHOD** -> messenger.ext.player_helpers.ClanInfo.isInClan (Runtime class dictionary)
- messenger.ext.player_helpers.ClanInfo - **DECLARES_METHOD** -> messenger.ext.player_helpers.ClanInfo.clear (Runtime class dictionary)
- messenger.ext.player_helpers.ClanInfo - **DECLARES_METHOD** -> messenger.ext.player_helpers.ClanInfo.update (Runtime class dictionary)
- messenger.ext.player_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- messenger.ext.player_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- messenger.ext.player_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.ext.player_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)