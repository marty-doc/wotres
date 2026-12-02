# notification.NotificationsCounter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/notification.NotificationsCounter
- **Objects:** 31
- **Updated:** 2026-12-02 11:22:06

## Objects

### notification.NotificationsCounter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/NotificationsCounter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "NotificationGroup", 
    "NotificationsCounter", 
    "PROTO_TYPE", 
    "_COUNT_ONLY_ONCE_INDEX", 
    "_CounterCollection", 
    "_GroupCounter", 
    "_InfoGroupCounter", 
    "_InviteGroupCounter", 
    "_OfferGroupCounter", 
    "absolute_import", 
    "prbInvitesProperty", 
    "proto_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter.NotificationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter.NotificationsCounter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "notification.NotificationsCounter._CounterCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter.PROTO_TYPE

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

### notification.NotificationsCounter._COUNT_ONLY_ONCE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._CounterCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addNotification", 
    "clear", 
    "count", 
    "removeNotification", 
    "reset", 
    "resetUnreadCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._CounterCollection.addNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, typeID, entityID, countOnlyOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._CounterCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._CounterCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._CounterCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._CounterCollection.count

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._CounterCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._CounterCollection.removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, typeID, entityID, countOnlyOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._CounterCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._CounterCollection.reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._CounterCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._CounterCollection.resetUnreadCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._CounterCollection"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._GroupCounter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addNotification", 
    "count", 
    "getGroupID", 
    "removeNotification", 
    "reset", 
    "resetUnreadCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._GroupCounter.addNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, countOnlyOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._GroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._GroupCounter.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._GroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._GroupCounter.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._GroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._GroupCounter.removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, countOnlyOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._GroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._GroupCounter.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._GroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._GroupCounter.resetUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._GroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._InfoGroupCounter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getGroupID", 
    "proto", 
    "resetUnreadCount"
  ], 
  "bases": [
    "notification.NotificationsCounter._GroupCounter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._InfoGroupCounter.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._InfoGroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._InfoGroupCounter.resetUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._InfoGroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### notification.NotificationsCounter._InviteGroupCounter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getGroupID", 
    "prbInvites", 
    "resetUnreadCount"
  ], 
  "bases": [
    "notification.NotificationsCounter._GroupCounter"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.NotificationsCounter._InviteGroupCounter.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._InviteGroupCounter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.NotificationsCounter._InviteGroupCounter.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationsCounter._InviteGroupCounter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.NotificationsCounter._InviteGroupCounter.resetUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._InviteGroupCounter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.NotificationsCounter._OfferGroupCounter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getGroupID"
  ], 
  "bases": [
    "notification.NotificationsCounter._GroupCounter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Store and Purchases

### notification.NotificationsCounter._OfferGroupCounter.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter._OfferGroupCounter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Store and Purchases

### notification.NotificationsCounter.prbInvitesProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### notification.NotificationsCounter.proto_getter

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

### notification.NotificationsCounter.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationsCounter.proto_getter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- notification.NotificationsCounter._OfferGroupCounter - **INHERITS** -> notification.NotificationsCounter._GroupCounter (Runtime class __bases__)
- notification.NotificationsCounter._OfferGroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._OfferGroupCounter.getGroupID (Runtime class dictionary)
- notification.NotificationsCounter._InviteGroupCounter - **INHERITS** -> notification.NotificationsCounter._GroupCounter (Runtime class __bases__)
- notification.NotificationsCounter._InviteGroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._InviteGroupCounter.resetUnreadCount (Runtime class dictionary)
- notification.NotificationsCounter._InviteGroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._InviteGroupCounter.getGroupID (Runtime class dictionary)
- notification.NotificationsCounter._InviteGroupCounter - **DECLARES_PROPERTY** -> notification.NotificationsCounter._InviteGroupCounter.prbInvites (Runtime property descriptor)
- notification.NotificationsCounter._InfoGroupCounter - **INHERITS** -> notification.NotificationsCounter._GroupCounter (Runtime class __bases__)
- notification.NotificationsCounter._InfoGroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._InfoGroupCounter.resetUnreadCount (Runtime class dictionary)
- notification.NotificationsCounter._InfoGroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._InfoGroupCounter.getGroupID (Runtime class dictionary)
- notification.NotificationsCounter.NotificationsCounter - **INHERITS** -> notification.NotificationsCounter._CounterCollection (Runtime class __bases__)
- notification.NotificationsCounter._CounterCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsCounter._CounterCollection - **DECLARES_METHOD** -> notification.NotificationsCounter._CounterCollection.count (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection - **DECLARES_METHOD** -> notification.NotificationsCounter._CounterCollection.reset (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection - **DECLARES_METHOD** -> notification.NotificationsCounter._CounterCollection.clear (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection - **DECLARES_METHOD** -> notification.NotificationsCounter._CounterCollection.removeNotification (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection - **DECLARES_METHOD** -> notification.NotificationsCounter._CounterCollection.resetUnreadCount (Runtime class dictionary)
- notification.NotificationsCounter._CounterCollection - **DECLARES_METHOD** -> notification.NotificationsCounter._CounterCollection.addNotification (Runtime class dictionary)
- notification.NotificationsCounter.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsCounter._GroupCounter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsCounter._GroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._GroupCounter.count (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._GroupCounter.reset (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._GroupCounter.getGroupID (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._GroupCounter.removeNotification (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._GroupCounter.resetUnreadCount (Runtime class dictionary)
- notification.NotificationsCounter._GroupCounter - **DECLARES_METHOD** -> notification.NotificationsCounter._GroupCounter.addNotification (Runtime class dictionary)
- notification.NotificationsCounter.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationsCounter.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- notification.NotificationsCounter.proto_getter - **DECLARES_METHOD** -> notification.NotificationsCounter.proto_getter.get (Runtime class dictionary)
- notification.NotificationsCounter.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)