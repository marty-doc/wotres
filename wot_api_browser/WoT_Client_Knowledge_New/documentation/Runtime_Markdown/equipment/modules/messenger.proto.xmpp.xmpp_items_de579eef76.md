# messenger.proto.xmpp.xmpp_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.xmpp_items
- **Objects:** 65
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.proto.xmpp.xmpp_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/xmpp_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BlockItem", 
    "ContactItem", 
    "PRESENCE", 
    "ResourceDictionary", 
    "RosterBlockItem", 
    "RosterItem", 
    "SubPendingItem", 
    "XMPP_ITEM_TYPE", 
    "_SUB", 
    "_SUB_NAMES", 
    "_SUB_TAGS", 
    "_SUB_TO_TAGS", 
    "_SUPPORTED_ITEMS", 
    "_SUPPORTED_ITEM_TYPE_TO_CLASS", 
    "_TAG", 
    "absolute_import", 
    "createItem", 
    "makeContactJID", 
    "time"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.BlockItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_setResource", 
    "getItemType", 
    "isOnline", 
    "setTrusted"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.BlockItem._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.BlockItem"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.BlockItem.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.BlockItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.BlockItem.isOnline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.BlockItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.BlockItem.setTrusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.BlockItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_jid", 
    "_removeResource", 
    "_resources", 
    "_setResource", 
    "_sub", 
    "_tags", 
    "_trusted", 
    "clear", 
    "getClientInfo", 
    "getGroups", 
    "getItemType", 
    "getJID", 
    "getPresence", 
    "getResources", 
    "getSubscription", 
    "getSubscriptionFrom", 
    "getSubscriptionTo", 
    "getTags", 
    "isOnline", 
    "isTrusted", 
    "removeTags", 
    "replace", 
    "setTrusted", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem._removeResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication, Resources and Configuration

### messenger.proto.xmpp.xmpp_items.ContactItem._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication, Resources and Configuration

### messenger.proto.xmpp.xmpp_items.ContactItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getClientInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getSubscriptionFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getSubscriptionTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.isOnline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.isTrusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.removeTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.setTrusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ContactItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ContactItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.PRESENCE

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

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ResourceDictionary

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

### messenger.proto.xmpp.xmpp_items.ResourceDictionary._ResourceDictionary__initHighestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.getHighestPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.getHighestPriorityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.removeResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.ResourceDictionary.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.ResourceDictionary"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterBlockItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_rosterItem", 
    "getItemType", 
    "getRosterGroups", 
    "getSubscription", 
    "replace", 
    "update"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.BlockItem"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.getRosterGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.getSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterBlockItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterBlockItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_groups", 
    "_updateSubTags", 
    "getGroups", 
    "getItemType", 
    "getJID", 
    "getPresence", 
    "getTags", 
    "replace", 
    "setTrusted", 
    "update"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem._updateSubTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem.getJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem.getPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem.setTrusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.RosterItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.RosterItem"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.xmpp.xmpp_items.SubPendingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_receivedAt", 
    "getItemType", 
    "receivedAt", 
    "setTrusted"
  ], 
  "bases": [
    "messenger.proto.xmpp.xmpp_items.ContactItem"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.SubPendingItem.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.SubPendingItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.SubPendingItem.receivedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.SubPendingItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.SubPendingItem.setTrusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items.SubPendingItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.XMPP_ITEM_TYPE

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

### messenger.proto.xmpp.xmpp_items._SUB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "PENDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items._TAG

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

### messenger.proto.xmpp.xmpp_items._TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items._TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items._TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items._TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items._TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items._TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items._TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_items._TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.createItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_items.makeContactJID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dbID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.xmpp_items.RosterBlockItem - **INHERITS** -> messenger.proto.xmpp.xmpp_items.BlockItem (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterBlockItem.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterBlockItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterBlockItem.replace (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterBlockItem.getSubscription (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterBlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterBlockItem.getRosterGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **INHERITS** -> messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem.getTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem._updateSubTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem.replace (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem.getPresence (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem.getJID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.RosterItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.RosterItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.PRESENCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ResourceDictionary.getTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ResourceDictionary.getHighestPriorityID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ResourceDictionary.setResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ResourceDictionary._ResourceDictionary__initHighestData (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ResourceDictionary.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ResourceDictionary.isEmpty (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ResourceDictionary.getHighestPriority (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ResourceDictionary - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ResourceDictionary.removeResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.BlockItem - **INHERITS** -> messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.BlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.BlockItem.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.BlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.BlockItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.BlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.BlockItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.BlockItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.BlockItem._setResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.SubPendingItem - **INHERITS** -> messenger.proto.xmpp.xmpp_items.ContactItem (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.SubPendingItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.SubPendingItem.receivedAt (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.SubPendingItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.SubPendingItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.SubPendingItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.SubPendingItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items._TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items._TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items._TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items._TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items._TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items._TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items._TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items._TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items._TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items - **IMPORTS** -> time (Runtime module namespace reference)
- messenger.proto.xmpp.xmpp_items._SUB - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.ContactItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getSubscriptionFrom (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.update (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.replace (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.isTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getItemType (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getJID (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getPresence (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getSubscription (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.clear (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getSubscriptionTo (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem._setResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.setTrusted (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem._removeResource (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.ContactItem - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_items.ContactItem.getResources (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_items.XMPP_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)