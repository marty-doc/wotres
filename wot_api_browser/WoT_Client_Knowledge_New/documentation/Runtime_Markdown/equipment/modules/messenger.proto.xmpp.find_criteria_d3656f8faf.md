# messenger.proto.xmpp.find_criteria

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.find_criteria
- **Objects:** 27
- **Updated:** 2026-12-02 11:22:01

## Objects

### messenger.proto.xmpp.find_criteria

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/find_criteria.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "GroupFindCriteria", 
    "IEntityFindCriteria", 
    "ItemsFindCriteria", 
    "MESSAGE_TYPE", 
    "MutedOnlyFindCriteria", 
    "PROTO_TYPE", 
    "RqFriendshipCriteria", 
    "USER_TAG", 
    "XMPPChannelByJIDFindCriteria", 
    "XMPPChannelByNameFindCriteria", 
    "XMPPChannelFindCriteria", 
    "XMPP_ITEM_TYPE", 
    "XmppClanChannelCriteria", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.GroupFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_GroupFindCriteria__groups", 
    "filter"
  ], 
  "bases": [
    "messenger.proto.xmpp.find_criteria.ItemsFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.GroupFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.GroupFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.IEntityFindCriteria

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

### messenger.proto.xmpp.find_criteria.IEntityFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.IEntityFindCriteria"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.find_criteria.ItemsFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ItemsFindCriteria__itemTypes", 
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.ItemsFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.ItemsFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.MutedOnlyFindCriteria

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

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.MutedOnlyFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.MutedOnlyFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.PROTO_TYPE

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

### messenger.proto.xmpp.find_criteria.RqFriendshipCriteria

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

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.RqFriendshipCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.RqFriendshipCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.USER_TAG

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

### messenger.proto.xmpp.find_criteria.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.XMPPChannelByJIDFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.XMPPChannelByJIDFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.XMPPChannelByJIDFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.XMPPChannelByNameFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.XMPPChannelByNameFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.XMPPChannelByNameFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.XMPPChannelFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.XMPPChannelFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.XMPPChannelFindCriteria"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.XMPP_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_ITEMS", 
    "EMPTY_ITEM", 
    "PERSISTENT_BLOCKING_LIST", 
    "ROSTER_BLOCK_ITEM", 
    "ROSTER_BLOCK_ITEMS", 
    "ROSTER_ITEM", 
    "ROSTER_ITEMS", 
    "ROSTER_LIST", 
    "SUB_PENDING", 
    "SUB_PENDING_ITEMS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.find_criteria.XmppClanChannelCriteria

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

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.find_criteria.XmppClanChannelCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.find_criteria.XmppClanChannelCriteria"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

## Relationships

- messenger.proto.xmpp.find_criteria.XMPPChannelByNameFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.XMPPChannelByNameFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.XMPPChannelByNameFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.RqFriendshipCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.RqFriendshipCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.RqFriendshipCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.IEntityFindCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.IEntityFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.IEntityFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.XMPP_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.ItemsFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.ItemsFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.ItemsFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.XMPPChannelByJIDFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.XMPPChannelByJIDFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.XMPPChannelByJIDFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.MutedOnlyFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.MutedOnlyFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.MutedOnlyFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.XmppClanChannelCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.XmppClanChannelCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.XmppClanChannelCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.GroupFindCriteria - **INHERITS** -> messenger.proto.xmpp.find_criteria.ItemsFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.GroupFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.GroupFindCriteria.filter (Runtime class dictionary)
- messenger.proto.xmpp.find_criteria.XMPPChannelFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- messenger.proto.xmpp.find_criteria.XMPPChannelFindCriteria - **DECLARES_METHOD** -> messenger.proto.xmpp.find_criteria.XMPPChannelFindCriteria.filter (Runtime class dictionary)