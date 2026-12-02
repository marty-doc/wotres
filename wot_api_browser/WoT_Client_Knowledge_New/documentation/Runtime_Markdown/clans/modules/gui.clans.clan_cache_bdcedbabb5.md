# gui.clans.clan_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.clan_cache
- **Objects:** 98
- **Updated:** 2026-12-02 11:04:48

## Objects

### gui.clans.clan_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/clan_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "CLAN_MEMBER_FLAGS", 
    "CONST_CONTAINER", 
    "ClanInfo", 
    "Event", 
    "IItemsCache", 
    "LOG_ERROR", 
    "MessengerStorageDescriptor", 
    "ProviderNames", 
    "UsersStorage", 
    "_ClanCache", 
    "adisp_async", 
    "adisp_process", 
    "code2str", 
    "dependency", 
    "g_clanCache", 
    "getAccountDatabaseID", 
    "getClanRoleString", 
    "html", 
    "namedtuple", 
    "passCensor", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.CLAN_MEMBER_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.ClanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getClanAbbrev", 
    "getClanName", 
    "getJoiningTime", 
    "getMembersFlags"
  ], 
  "bases": [
    "gui.clans.clan_cache.ClanInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.ClanInfo.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.ClanInfo.getClanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.ClanInfo.getJoiningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.ClanInfo.getMembersFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.ClanInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_cache.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_cache.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.clans.clan_cache.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_cache.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.MessengerStorageDescriptor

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

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Social Features and Communication

### gui.clans.clan_cache.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Social Features and Communication

### gui.clans.clan_cache.ProviderNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CLAN_SUPPLY", 
    "MISSIONS", 
    "STRONGHOLD", 
    "STRONGHOLD_EVENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_ClanCache__me_onClanMembersListChanged", 
    "_ClanCache__registerProvider", 
    "_ClanCache__startProviders", 
    "_ClanCache__stopProviders", 
    "_valueResponse", 
    "clanAbbrev", 
    "clanCommanderName", 
    "clanDBID", 
    "clanDescription", 
    "clanInfo", 
    "clanMembers", 
    "clanMotto", 
    "clanName", 
    "clanRole", 
    "clanSupplyProvider", 
    "clanTag", 
    "clear", 
    "fini", 
    "getClanEmblemTextureID", 
    "getClanRoleUserString", 
    "getFileFromServer", 
    "init", 
    "isClanLeader", 
    "isInClan", 
    "itemsCache", 
    "onAccountShowGUI", 
    "onAvatarBecomePlayer", 
    "onClanInfoReceived", 
    "onDisconnected", 
    "strongholdEventProvider", 
    "strongholdProvider", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache._ClanCache__me_onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache._ClanCache__registerProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, providerName, providerClazz, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache._ClanCache__startProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache._ClanCache__stopProviders

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache._valueResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resID, value, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanCommanderName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanMembers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanMotto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanSupplyProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clanTag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.getClanEmblemTextureID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Graphics and Rendering

### gui.clans.clan_cache._ClanCache.getClanRoleUserString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.getFileFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.isClanLeader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.isInClan

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.onClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache._ClanCache.strongholdEventProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.clan_cache._ClanCache.strongholdProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.clan_cache.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.clans.clan_cache.code2str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.getClanRoleString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.clan_cache.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.clan_cache - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.clans.clan_cache.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.clans.clan_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.clans.clan_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache.IItemsCache.items (Runtime property descriptor)
- gui.clans.clan_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.clans.clan_cache.IItemsCache - **DECLARES_METHOD** -> gui.clans.clan_cache.IItemsCache.update (Runtime class dictionary)
- gui.clans.clan_cache.IItemsCache - **DECLARES_METHOD** -> gui.clans.clan_cache.IItemsCache.fini (Runtime class dictionary)
- gui.clans.clan_cache.IItemsCache - **DECLARES_METHOD** -> gui.clans.clan_cache.IItemsCache.init (Runtime class dictionary)
- gui.clans.clan_cache.IItemsCache - **DECLARES_METHOD** -> gui.clans.clan_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.clans.clan_cache.CLAN_MEMBER_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_cache.ProviderNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_cache.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.clans.clan_cache.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.clans.clan_cache.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_cache.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_cache.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_cache.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_cache.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_cache.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_cache.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.clan_cache.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.clan_cache.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.clan_cache.ClanInfo - **INHERITS** -> gui.clans.clan_cache.ClanInfo (Runtime class __bases__)
- gui.clans.clan_cache.ClanInfo - **DECLARES_METHOD** -> gui.clans.clan_cache.ClanInfo.getClanAbbrev (Runtime class dictionary)
- gui.clans.clan_cache.ClanInfo - **DECLARES_METHOD** -> gui.clans.clan_cache.ClanInfo.getClanName (Runtime class dictionary)
- gui.clans.clan_cache.ClanInfo - **DECLARES_METHOD** -> gui.clans.clan_cache.ClanInfo.getMembersFlags (Runtime class dictionary)
- gui.clans.clan_cache.ClanInfo - **DECLARES_METHOD** -> gui.clans.clan_cache.ClanInfo.getJoiningTime (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.reduce (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.all (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getUser (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.removeUser (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getCount (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.removeTags (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.setUser (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.isClanMember (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage._getCachedData (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage._setCachedData (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.addUser (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.clear (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getList (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.switch (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.clans.clan_cache.UsersStorage - **DECLARES_METHOD** -> gui.clans.clan_cache.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache._ClanCache__startProviders (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanName (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache._valueResponse (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.fini (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.onAvatarBecomePlayer (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.isInClan (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.onClanInfoReceived (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.getFileFromServer (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.onAccountShowGUI (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanAbbrev (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache._ClanCache__stopProviders (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.init (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanSupplyProvider (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.getClanEmblemTextureID (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanTag (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanRole (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanCommanderName (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanInfo (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache._ClanCache__registerProvider (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.onDisconnected (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.strongholdEventProvider (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.isClanLeader (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanMotto (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanDescription (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache._ClanCache__me_onClanMembersListChanged (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanMembers (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.clanDBID (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_PROPERTY** -> gui.clans.clan_cache._ClanCache.strongholdProvider (Runtime property descriptor)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.clear (Runtime class dictionary)
- gui.clans.clan_cache._ClanCache - **DECLARES_METHOD** -> gui.clans.clan_cache._ClanCache.getClanRoleUserString (Runtime class dictionary)
- gui.clans.clan_cache.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.clans.clan_cache.Event - **DECLARES_METHOD** -> gui.clans.clan_cache.Event.clear (Runtime class dictionary)
- gui.clans.clan_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.clans.clan_cache - **IMPORTS** -> helpers.html (Runtime module namespace reference)
- gui.clans.clan_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.clans.clan_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)