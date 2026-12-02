# messenger.proto.bw_chat2.entities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2.entities
- **Objects:** 68
- **Updated:** 2026-12-02 11:21:56

## Objects

### messenger.proto.bw_chat2.entities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/entities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BWBattleChannelEntity", 
    "BWMemberEntity", 
    "BWUnitChannelEntity", 
    "CHAT_TYPE", 
    "ChannelEntity", 
    "ChannelProtoData", 
    "MemberEntity", 
    "PREBATTLE_TYPE_NAMES", 
    "PROTO_TYPE", 
    "_BWChannelEntity", 
    "absolute_import", 
    "channel_num_gen"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getFullName", 
    "getID", 
    "getName", 
    "isBattle"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.entities._BWChannelEntity"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWBattleChannelEntity.isBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWBattleChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWMemberEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDatabaseID", 
    "getProtoType"
  ], 
  "bases": [
    "messenger.proto.entities.MemberEntity"
  ]
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWMemberEntity.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWMemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWMemberEntity.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWMemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getFullName", 
    "getID", 
    "getName", 
    "getPrebattleType", 
    "isPrebattle"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.entities._BWChannelEntity"
  ]
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.BWUnitChannelEntity.isPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.BWUnitChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.CHAT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ARENA", 
    "UNIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.entities.ChannelEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_clientID", 
    "_data", 
    "_history", 
    "_isJoined", 
    "_members", 
    "_onMemberStatusChanged", 
    "_unreadMessages", 
    "addMembers", 
    "addMessage", 
    "addUnreadMessage", 
    "clear", 
    "clearHistory", 
    "clearMembers", 
    "clearUnreadMessages", 
    "getClientID", 
    "getFullName", 
    "getHistory", 
    "getMember", 
    "getMembers", 
    "getName", 
    "getPrebattleType", 
    "getPrimaryOrder", 
    "getProtoData", 
    "getUnreadMessages", 
    "hasMember", 
    "haveMembers", 
    "isBattle", 
    "isJoined", 
    "isLazy", 
    "isMessageShown", 
    "isPrebattle", 
    "isPrivate", 
    "isSystem", 
    "removeMembers", 
    "setClientID", 
    "setJoined", 
    "setMessageShown", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity", 
    "messenger.proto.events.ChannelEvents"
  ]
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity._onMemberStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, member)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.addMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.addUnreadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.clearHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.clearMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.clearUnreadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Client-Server Communication, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getPrimaryOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getProtoData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.getUnreadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.hasMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.haveMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.isBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.isJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.isLazy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.isMessageShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.isPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, Battle Logic, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.isPrivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.isSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components, Platform and System Integration

### messenger.proto.bw_chat2.entities.ChannelEntity.removeMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, membersIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.setClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Client-Server Communication, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.setJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isJoined)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.setMessageShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.ChannelProtoData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ChannelProtoData(chatType, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chatType", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.entities.ChannelProtoData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.entities.ChannelProtoData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ChannelProtoData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.entities.ChannelProtoData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ChannelProtoData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.entities.ChannelProtoData.chatType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.entities.ChannelProtoData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.entities.ChannelProtoData"
}

**Additional Topics:** Social Features and Communication, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.entities.MemberEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_memberID", 
    "_nickName", 
    "_status", 
    "getDatabaseID", 
    "getFullName", 
    "getID", 
    "getName", 
    "getStatus", 
    "isOnline", 
    "lobbyContext", 
    "setStatus", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity", 
    "messenger.proto.events.MemberEvents"
  ]
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.MemberEntity.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.MemberEntity.getFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.MemberEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.MemberEntity.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.MemberEntity.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.MemberEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.MemberEntity.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.MemberEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities.MemberEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities.PROTO_TYPE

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

### messenger.proto.bw_chat2.entities._BWChannelEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getProtoType", 
    "isSystem"
  ], 
  "bases": [
    "messenger.proto.entities.ChannelEntity"
  ]
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities._BWChannelEntity.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities._BWChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.bw_chat2.entities._BWChannelEntity.isSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.entities._BWChannelEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components, Platform and System Integration

## Relationships

- messenger.proto.bw_chat2.entities.ChannelProtoData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.ChannelProtoData - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.entities.ChannelProtoData.settings (Runtime property descriptor)
- messenger.proto.bw_chat2.entities.ChannelProtoData - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelProtoData._make (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelProtoData - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.entities.ChannelProtoData.chatType (Runtime property descriptor)
- messenger.proto.bw_chat2.entities.ChannelProtoData - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelProtoData._replace (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelProtoData - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelProtoData._asdict (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity - **INHERITS** -> messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.MemberEntity - **INHERITS** -> messenger.proto.events.MemberEvents (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.MemberEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.MemberEntity.getName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.MemberEntity.getStatus (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.MemberEntity.update (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.MemberEntity.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.MemberEntity.setStatus (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.MemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.MemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.MemberEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.CHAT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.BWMemberEntity - **INHERITS** -> messenger.proto.entities.MemberEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.BWMemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWMemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWMemberEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWMemberEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **INHERITS** -> messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.ChannelEntity - **INHERITS** -> messenger.proto.events.ChannelEvents (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.hasMember (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.isMessageShown (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.addMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.isJoined (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.removeMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.setClientID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.isPrivate (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getClientID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.setJoined (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.clearMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.update (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.clearUnreadMessages (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity._onMemberStatusChanged (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getUnreadMessages (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.addMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.haveMembers (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getHistory (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.clearHistory (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getMember (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.addUnreadMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.isLazy (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getPrimaryOrder (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.getProtoData (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.ChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.ChannelEntity.setMessageShown (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity - **INHERITS** -> messenger.proto.bw_chat2.entities._BWChannelEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWBattleChannelEntity.getName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWBattleChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWBattleChannelEntity.isBattle (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity - **INHERITS** -> messenger.proto.bw_chat2.entities._BWChannelEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getFullName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWUnitChannelEntity.isPrebattle (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getName (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.BWUnitChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities.BWUnitChannelEntity.getPrebattleType (Runtime class dictionary)
- messenger.proto.bw_chat2.entities._BWChannelEntity - **INHERITS** -> messenger.proto.entities.ChannelEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.entities._BWChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities._BWChannelEntity.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.entities._BWChannelEntity - **DECLARES_METHOD** -> messenger.proto.bw_chat2.entities._BWChannelEntity.isSystem (Runtime class dictionary)
- messenger.proto.bw_chat2.entities.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.entities - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)