# web.web_client_api.ui.chat

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.chat
- **Objects:** 46
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.ui.chat

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/chat.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ChatWebApiMixin", 
    "Field", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "SPA_ID_TYPES", 
    "UsersStorage", 
    "W2CSchema", 
    "_OpenChatSchema", 
    "absolute_import", 
    "basestring", 
    "proto_getter", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.ChatWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "openChat", 
    "proto", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.ChatWebApiMixin.openChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.ChatWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.Field"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.Field"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### web.web_client_api.ui.chat.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### web.web_client_api.ui.chat.PROTO_TYPE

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat._OpenChatSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "user_id", 
    "user_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### web.web_client_api.ui.chat.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.chat.proto_getter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### web.web_client_api.ui.chat.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- web.web_client_api.ui.chat.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.chat.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- web.web_client_api.ui.chat.MessengerStorageDescriptor - **DECLARES_METHOD** -> web.web_client_api.ui.chat.MessengerStorageDescriptor.get (Runtime class dictionary)
- web.web_client_api.ui.chat.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.chat.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getEmptyGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.reduce (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.all (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getGroupsDict (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getUser (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.removeUser (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.isGroupEmpty (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getCount (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage._getServerRevKey (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.removeTags (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.markAsBreaker (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getOpenedGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.setOpenedGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.setUser (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.setClanMembersList (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.clearBreakers (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.isClanMember (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getUserGuiType (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage._getCachedData (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage._setCachedData (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.addUser (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.clear (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getList (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.switch (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.isGroupExists (Runtime class dictionary)
- web.web_client_api.ui.chat.UsersStorage - **DECLARES_METHOD** -> web.web_client_api.ui.chat.UsersStorage.addEmptyGroup (Runtime class dictionary)
- web.web_client_api.ui.chat.ChatWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.chat.ChatWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.chat.ChatWebApiMixin.openChat (Runtime class dictionary)
- web.web_client_api.ui.chat.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.chat.Field - **DECLARES_METHOD** -> web.web_client_api.ui.chat.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.chat.Field - **DECLARES_METHOD** -> web.web_client_api.ui.chat.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.chat._OpenChatSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.chat.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.chat.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- web.web_client_api.ui.chat.proto_getter - **DECLARES_METHOD** -> web.web_client_api.ui.chat.proto_getter.get (Runtime class dictionary)