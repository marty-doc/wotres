# messenger.proto.bw_chat2.UsersHandler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.bw_chat2.UsersHandler
- **Objects:** 60
- **Updated:** 2026-12-02 11:21:56

## Objects

### messenger.proto.bw_chat2.UsersHandler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/UsersHandler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "GAME_ONLINE_STATUS", 
    "LOG_WARNING", 
    "MessengerStorageDescriptor", 
    "SearchResultIterator", 
    "USER_TAG", 
    "UsersHandler", 
    "UsersStorage", 
    "_ACTIONS", 
    "absolute_import", 
    "bw2_provider", 
    "g_messengerEvents", 
    "limits", 
    "messageArgs"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.addBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.removeBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model, XML and Game Configuration

### messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model, XML and Game Configuration

### messenger.proto.bw_chat2.UsersHandler.SearchResultIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.USER_TAG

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.USER_TAG"
}

### messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.USER_TAG"
}

### messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "clear", 
    "findUsers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseDictHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersHandler._onResponseFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersHandler._onResponseSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersHandler"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersHandler.findUsers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler - **IMPORTS** -> messenger.proto.bw_chat2.limits (Runtime module namespace reference)
- messenger.proto.bw_chat2.UsersHandler - **IMPORTS** -> messenger.proto.bw_chat2.provider (Runtime module namespace reference)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.all (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler - **INHERITS** -> messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersHandler.findUsers (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.UsersHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.UsersHandler._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.removeBit (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.update (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.GAME_ONLINE_STATUS.addBit (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler.USER_TAG - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.USER_TAG.filterClosedContactsTags (Runtime class dictionary)