# messenger.proto.shared_find_criteria

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.shared_find_criteria
- **Objects:** 27
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.shared_find_criteria

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/shared_find_criteria.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "FriendsFindCriteria", 
    "IEntityFindCriteria", 
    "IgnoredFindCriteria", 
    "LOG_WARNING", 
    "MutedFindCriteria", 
    "MutualFriendsFindCriteria", 
    "OnlineFindCriteria", 
    "PendingFriendsCandidatesFindCriteria", 
    "ProtoFindCriteria", 
    "USER_TAG", 
    "UserTagsFindCriteria", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.FriendsFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.IEntityFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.shared_find_criteria.IEntityFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.IEntityFindCriteria"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.shared_find_criteria.IgnoredFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setOnlineMode"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.IgnoredFindCriteria.setOnlineMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onlineMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.IgnoredFindCriteria"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### messenger.proto.shared_find_criteria.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.shared_find_criteria.MutedFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.MutualFriendsFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.FriendsFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.MutualFriendsFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.MutualFriendsFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.OnlineFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_checkOnlineMode", 
    "filter", 
    "getOnlineMode", 
    "setOnlineMode"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.OnlineFindCriteria._checkOnlineMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.OnlineFindCriteria"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### messenger.proto.shared_find_criteria.OnlineFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.OnlineFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.OnlineFindCriteria.getOnlineMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.OnlineFindCriteria"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### messenger.proto.shared_find_criteria.OnlineFindCriteria.setOnlineMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onlineMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.OnlineFindCriteria"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### messenger.proto.shared_find_criteria.PendingFriendsCandidatesFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.ProtoFindCriteria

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

### messenger.proto.shared_find_criteria.ProtoFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.ProtoFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.USER_TAG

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

### messenger.proto.shared_find_criteria.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.UserTagsFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addTags", 
    "filter", 
    "removeTags"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.OnlineFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.UserTagsFindCriteria.addTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.UserTagsFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_find_criteria.UserTagsFindCriteria.removeTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.shared_find_criteria.MutualFriendsFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.FriendsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.MutualFriendsFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.MutualFriendsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.FriendsFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.shared_find_criteria.USER_TAG - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.USER_TAG - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.USER_TAG - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.USER_TAG - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.IgnoredFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.IgnoredFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.IgnoredFindCriteria.setOnlineMode (Runtime class dictionary)
- messenger.proto.shared_find_criteria.PendingFriendsCandidatesFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.IEntityFindCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.shared_find_criteria.IEntityFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.IEntityFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.OnlineFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.OnlineFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.OnlineFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.OnlineFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.OnlineFindCriteria._checkOnlineMode (Runtime class dictionary)
- messenger.proto.shared_find_criteria.OnlineFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.OnlineFindCriteria.setOnlineMode (Runtime class dictionary)
- messenger.proto.shared_find_criteria.OnlineFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.OnlineFindCriteria.getOnlineMode (Runtime class dictionary)
- messenger.proto.shared_find_criteria.MutedFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.ProtoFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.ProtoFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.ProtoFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.UserTagsFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.OnlineFindCriteria (Runtime class __bases__)
- messenger.proto.shared_find_criteria.UserTagsFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.shared_find_criteria.UserTagsFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria.removeTags (Runtime class dictionary)
- messenger.proto.shared_find_criteria.UserTagsFindCriteria - **DECLARES_METHOD** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria.addTags (Runtime class dictionary)