# messenger.proto.xmpp.spa_requesters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/messenger.proto.xmpp.spa_requesters
- **Objects:** 65
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.proto.xmpp.spa_requesters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/spa_requesters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AsyncNicknameResolver", 
    "CLIENT_ERROR_ID", 
    "CLIENT_LOG_AREA", 
    "ClientError", 
    "ClientEventsHandler", 
    "IQ_TYPE", 
    "MessengerStorageDescriptor", 
    "NicknameResolver", 
    "SharedUserEntity", 
    "UsersStorage", 
    "_EVENT", 
    "absolute_import", 
    "adisp_async", 
    "createServerIQError", 
    "g_logOutput", 
    "spa_resolver"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "resolve"
  ], 
  "bases": [
    "messenger.proto.xmpp.spa_requesters.NicknameResolver"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver.resolve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.CLIENT_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.CLIENT_LOG_AREA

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_error", 
    "_kwargs", 
    "createError", 
    "getErrorID", 
    "getErrorName", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientError"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientError.getErrorID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientError"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientError.getErrorName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientError"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientError"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientEventsHandler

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientEventsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientEventsHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.ClientEventsHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.IQ_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.NicknameResolver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_NicknameResolver__doCallback", 
    "_NicknameResolver__handleDisconnected", 
    "_NicknameResolver__handleIQ", 
    "clear", 
    "registerHandlers", 
    "resolve", 
    "unregisterHandlers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__doCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__handleDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.NicknameResolver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.NicknameResolver.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.NicknameResolver.resolve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.NicknameResolver.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.NicknameResolver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.SharedUserEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.spa_requesters.SharedUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.spa_requesters.SharedUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.spa_requesters.SharedUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.spa_requesters.SharedUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.SharedUserEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Missions and Objectives

### messenger.proto.xmpp.spa_requesters.UsersStorage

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.spa_requesters.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters._EVENT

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.createServerIQError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.spa_requesters.g_logOutput

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

## Relationships

- messenger.proto.xmpp.spa_requesters.CLIENT_LOG_AREA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver - **INHERITS** -> messenger.proto.xmpp.spa_requesters.NicknameResolver (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.AsyncNicknameResolver.resolve (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientEventsHandler - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters._EVENT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientError - **INHERITS** -> messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.ClientError - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.ClientError.getErrorID (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientError - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.ClientError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientError - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.ClientError.getErrorName (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.ClientError - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.ClientError.createError (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters - **IMPORTS** -> messenger.proto.xmpp.extensions.spa_resolver (Runtime module namespace reference)
- messenger.proto.xmpp.spa_requesters - **EXPOSES_RUNTIME_INSTANCE** -> messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.spa_requesters.NicknameResolver - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.NicknameResolver.resolve (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.NicknameResolver.clear (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.NicknameResolver._NicknameResolver__doCallback (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.NicknameResolver.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.NicknameResolver - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.NicknameResolver.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.spa_requesters.CLIENT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.xmpp.spa_requesters.MessengerStorageDescriptor.get (Runtime class dictionary)