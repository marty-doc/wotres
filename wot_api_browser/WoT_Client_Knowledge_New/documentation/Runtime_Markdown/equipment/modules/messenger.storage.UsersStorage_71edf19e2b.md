# messenger.storage.UsersStorage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.storage.UsersStorage
- **Objects:** 71
- **Updated:** 2026-12-02 11:22:04

## Objects

### messenger.storage.UsersStorage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/storage/UsersStorage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BREAKERS_MAX_LENGTH", 
    "MESSENGER_SCOPE", 
    "RevCachedStorage", 
    "USER_GUI_TYPE", 
    "USER_TAG", 
    "UserEntityScope", 
    "UsersStorage", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "deque", 
    "lfilter", 
    "listvalues", 
    "logging", 
    "normalizeGroupId", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.BREAKERS_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.MESSENGER_SCOPE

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

### messenger.storage.UsersStorage.RevCachedStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_RevCachedStorage__getServerRev", 
    "_RevCachedStorage__isRevRqSent", 
    "_RevCachedStorage__onSyncCompleted", 
    "_RevCachedStorage__record", 
    "_RevCachedStorage__reset", 
    "_RevCachedStorage__rev", 
    "_RevCachedStorage__setServerRev", 
    "_getServerRevKey", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "nextRev", 
    "restoreFromCache", 
    "settingsCache"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__getServerRev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__setServerRev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage.makeRecordInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage.nextRev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.RevCachedStorage.restoreFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### messenger.storage.UsersStorage.USER_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.USER_TAG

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

### messenger.storage.UsersStorage.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UserEntityScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage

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

### messenger.storage.UsersStorage.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage._logger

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

### messenger.storage.UsersStorage.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.UsersStorage.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.defaultdict"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.UsersStorage.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.normalizeGroupId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.storage.UsersStorage.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.storage.UsersStorage.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- messenger.storage.UsersStorage.defaultdict - **DECLARES_METHOD** -> messenger.storage.UsersStorage.defaultdict.copy (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.extend (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.appendleft (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.popleft (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.pop (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.remove (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.append (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.reverse (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.count (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.rotate (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.clear (Runtime class dictionary)
- messenger.storage.UsersStorage.deque - **DECLARES_METHOD** -> messenger.storage.UsersStorage.deque.extendleft (Runtime class dictionary)
- messenger.storage.UsersStorage.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.storage.UsersStorage - **IMPORTS** -> logging (Runtime module namespace reference)
- messenger.storage.UsersStorage.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.UsersStorage.USER_TAG - **DECLARES_METHOD** -> messenger.storage.UsersStorage.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.storage.UsersStorage.USER_TAG - **DECLARES_METHOD** -> messenger.storage.UsersStorage.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.storage.UsersStorage.USER_TAG - **DECLARES_METHOD** -> messenger.storage.UsersStorage.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.storage.UsersStorage.USER_TAG - **DECLARES_METHOD** -> messenger.storage.UsersStorage.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.storage.UsersStorage.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.UsersStorage.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.reduce (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.all (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getUser (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.removeUser (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getCount (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.removeTags (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.setUser (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.addUser (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.clear (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getList (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.switch (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.storage.UsersStorage.UsersStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.storage.UsersStorage - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- messenger.storage.UsersStorage - **IMPORTS** -> typing (Runtime module namespace reference)
- messenger.storage.UsersStorage.RevCachedStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__onSyncCompleted (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage.nextRev (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__getServerRev (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__setServerRev (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage.init (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage._RevCachedStorage__reset (Runtime class dictionary)
- messenger.storage.UsersStorage.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.UsersStorage.RevCachedStorage.clear (Runtime class dictionary)
- messenger.storage.UsersStorage.USER_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)