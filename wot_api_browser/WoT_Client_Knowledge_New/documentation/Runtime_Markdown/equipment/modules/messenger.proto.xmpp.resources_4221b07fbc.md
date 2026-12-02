# messenger.proto.xmpp.resources

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.resources
- **Objects:** 45
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.resources

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/resources.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "IGR_TYPE", 
    "PRESENCE", 
    "PRESENCES_ORDER", 
    "PrioritySortKey", 
    "ReprInjector", 
    "Resource", 
    "ResourceDictionary", 
    "SortKey", 
    "USER_TAG", 
    "WGExtsInfo", 
    "WG_GAMES", 
    "absolute_import", 
    "cmp", 
    "g_settings"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.PRESENCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.PrioritySortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "resItem"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.PrioritySortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.PrioritySortKey"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ReprInjector"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ReprInjector"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.Resource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Resource__mucInfo", 
    "_Resource__order", 
    "_Resource__wgExts", 
    "getBanInfo", 
    "getClanInfo", 
    "getClientInfo", 
    "getMucInfo", 
    "getOrder", 
    "getTags", 
    "getWgDatabaseID", 
    "getWgNickname", 
    "message", 
    "presence", 
    "priority", 
    "replace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.getClientInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.getMucInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.getWgDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.getWgNickname

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.Resource.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.Resource"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ResourceDictionary__highest", 
    "_ResourceDictionary__initHighestData", 
    "_ResourceDictionary__resources", 
    "clear", 
    "getHighestPriority", 
    "getHighestPriorityID", 
    "getTags", 
    "isEmpty", 
    "removeResource", 
    "setResource"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary._ResourceDictionary__initHighestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary.getHighestPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary.getHighestPriorityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary.removeResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.ResourceDictionary.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.SortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.SortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.SortKey"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.USER_TAG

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

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.USER_TAG"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.USER_TAG"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.USER_TAG"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.USER_TAG"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WGExtsInfo(dbID, nickname, client, clan, ban)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ban", 
    "clan", 
    "client", 
    "dbID", 
    "nickname"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WGExtsInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WGExtsInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo.ban

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo.clan

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo.client

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo.dbID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.WGExtsInfo.nickname

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.WG_GAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.resources.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

## Relationships

- messenger.proto.xmpp.resources.PRESENCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.PrioritySortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- messenger.proto.xmpp.resources.PrioritySortKey - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.PrioritySortKey._cmp (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.getTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.getMucInfo (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.replace (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.getOrder (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.getWgDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.Resource.getWgNickname (Runtime class dictionary)
- messenger.proto.xmpp.resources.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.ReprInjector - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.xmpp.resources.ReprInjector - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.xmpp.resources.SortKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.SortKey - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.SortKey._cmp (Runtime class dictionary)
- messenger.proto.xmpp.resources.WGExtsInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.resources.WGExtsInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.WGExtsInfo._make (Runtime class dictionary)
- messenger.proto.xmpp.resources.WGExtsInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.WGExtsInfo._replace (Runtime class dictionary)
- messenger.proto.xmpp.resources.WGExtsInfo - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.WGExtsInfo._asdict (Runtime class dictionary)
- messenger.proto.xmpp.resources.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.resources.WGExtsInfo.nickname (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.resources.WGExtsInfo.clan (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.resources.WGExtsInfo.dbID (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.resources.WGExtsInfo.client (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo - **DECLARES_PROPERTY** -> messenger.proto.xmpp.resources.WGExtsInfo.ban (Runtime property descriptor)
- messenger.proto.xmpp.resources.ResourceDictionary - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ResourceDictionary.getTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ResourceDictionary.getHighestPriorityID (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ResourceDictionary.setResource (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ResourceDictionary._ResourceDictionary__initHighestData (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ResourceDictionary.clear (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ResourceDictionary.isEmpty (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ResourceDictionary.getHighestPriority (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.ResourceDictionary.removeResource (Runtime class dictionary)
- messenger.proto.xmpp.resources.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.resources.USER_TAG.filterClosedContactsTags (Runtime class dictionary)