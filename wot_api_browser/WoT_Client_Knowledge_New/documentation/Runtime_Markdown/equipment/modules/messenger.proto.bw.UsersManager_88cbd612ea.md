# messenger.proto.bw.UsersManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw.UsersManager
- **Objects:** 85
- **Updated:** 2026-12-02 11:21:55

## Objects

### messenger.proto.bw.UsersManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/UsersManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CLIENT_ACTION_ID", 
    "ChatActionsListener", 
    "MESSENGER_SCOPE", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "ProtoFindCriteria", 
    "UsersManager", 
    "UsersStorage", 
    "_ACTION_ID", 
    "_TAG", 
    "_getTagsByRoster", 
    "absolute_import", 
    "chat_shared", 
    "entities", 
    "g_messengerEvents", 
    "getPlayerDatabaseID", 
    "long", 
    "notations", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.CLIENT_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.UsersManager.ChatActionsListener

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

### messenger.proto.bw.UsersManager.ChatActionsListener.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.UsersManager.ChatActionsListener.handleChatActionFailureEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.ChatActionsListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.UsersManager.ChatActionsListener.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.UsersManager.ChatActionsListener.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.UsersManager.MESSENGER_SCOPE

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

### messenger.proto.bw.UsersManager.MessengerStorageDescriptor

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

### messenger.proto.bw.UsersManager.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.proto.bw.UsersManager.PROTO_TYPE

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

### messenger.proto.bw.UsersManager.ProtoFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ProtoFindCriteria__protoType", 
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.ProtoFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.ProtoFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_UsersManager__addContactsListeners", 
    "_UsersManager__ce_onConnectStateChanged", 
    "_UsersManager__onAddFriend", 
    "_UsersManager__onAddIgnored", 
    "_UsersManager__onCommandInCooldown", 
    "_UsersManager__onFriendStatusUpdate", 
    "_UsersManager__onIncorrectCharacter", 
    "_UsersManager__onRemoveFriend", 
    "_UsersManager__onRemoveIgnored", 
    "_UsersManager__onRosterReceived", 
    "_UsersManager__onSetMuted", 
    "_UsersManager__onUnsetMuted", 
    "_UsersManager__onUserRosterChange", 
    "_UsersManager__onUserRosterRemoved", 
    "addFriend", 
    "addIgnored", 
    "addListeners", 
    "clear", 
    "createPrivateChannel", 
    "removeAllListeners", 
    "removeFriend", 
    "removeIgnored", 
    "requestFriendStatus", 
    "requestUsersRoster", 
    "setMuted", 
    "switch", 
    "unsetMuted", 
    "usersStorage", 
    "view"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__addContactsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__ce_onConnectStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onAddFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onAddIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onCommandInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onFriendStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onIncorrectCharacter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onRemoveFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onRemoveIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onSetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onUnsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onUserRosterChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager._UsersManager__onUserRosterRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction, actionID, exclude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.addIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.createPrivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, friendID, friendName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.requestFriendStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw.UsersManager.UsersManager.requestUsersRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.setMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.unsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersManager.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage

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

### messenger.proto.bw.UsersManager.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._TAG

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

### messenger.proto.bw.UsersManager._TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager._TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager._TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager._TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager._TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._getTagsByRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bwRoster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.bw.UsersManager.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.bw.UsersManager.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.proto.bw.UsersManager.ChatActionsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.UsersManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.UsersManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.UsersManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw.UsersManager.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.UsersManager._TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.UsersManager._TAG - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.bw.UsersManager._TAG - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.bw.UsersManager._TAG - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.bw.UsersManager._TAG - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.bw.UsersManager._ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.UsersManager - **IMPORTS** -> messenger.proto.notations (Runtime module namespace reference)
- messenger.proto.bw.UsersManager.ProtoFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.bw.UsersManager.ProtoFindCriteria - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.ProtoFindCriteria.filter (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **INHERITS** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onRosterReceived (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.setMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onSetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.removeFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onUserRosterRemoved (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__ce_onConnectStateChanged (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onUserRosterChange (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.createPrivateChannel (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onRemoveFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__addContactsListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.removeIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.addFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onFriendStatusUpdate (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onUnsetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.clear (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.addIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onAddIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.unsetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onAddFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.switch (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onRemoveIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.requestUsersRoster (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.requestFriendStatus (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager._UsersManager__onIncorrectCharacter (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersManager.view (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **IMPORTS** -> chat_shared (Runtime module namespace reference)
- messenger.proto.bw.UsersManager.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.UsersManager.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw.UsersManager.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw.UsersManager.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.UsersManager.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.all (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.bw.UsersManager.UsersStorage - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.bw.UsersManager.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.UsersManager.long - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.long.conjugate (Runtime class dictionary)
- messenger.proto.bw.UsersManager.long - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.long.bit_length (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **IMPORTS** -> messenger.proto.bw.entities (Runtime module namespace reference)
- messenger.proto.bw.UsersManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)