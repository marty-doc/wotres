# messenger.proto.xmpp.xmpp_limits

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.xmpp_limits
- **Objects:** 17
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.proto.xmpp.xmpp_limits

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/xmpp_limits.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FindUserSearchLimits", 
    "IProtoLimits", 
    "IUserSearchLimits", 
    "MESSAGE_LIMIT", 
    "MessageLimits", 
    "USER_SEARCH_LIMITS", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMaxResultSize", 
    "getRequestCooldown"
  ], 
  "bases": [
    "messenger.proto.interfaces.IUserSearchLimits"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits.getMaxResultSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits.getRequestCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.IProtoLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.IProtoLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.IProtoLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.IProtoLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.IUserSearchLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMaxResultSize", 
    "getRequestCooldown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.IUserSearchLimits.getMaxResultSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IUserSearchLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.IUserSearchLimits.getRequestCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IUserSearchLimits"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.MESSAGE_LIMIT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COOLDOWN", 
    "HISTORY_MAX_LEN", 
    "MESSAGE_MAX_SIZE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.MessageLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoLimits"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.MessageLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.MessageLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.MessageLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.MessageLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.MessageLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.MessageLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_limits.USER_SEARCH_LIMITS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.xmpp_limits.MESSAGE_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.IUserSearchLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.IUserSearchLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.IUserSearchLimits.getRequestCooldown (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.IUserSearchLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.IUserSearchLimits.getMaxResultSize (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.MessageLimits - **INHERITS** -> messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.MessageLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.MessageLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.MessageLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.MessageLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.MessageLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.MessageLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits - **INHERITS** -> messenger.proto.interfaces.IUserSearchLimits (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits.getRequestCooldown (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits.getMaxResultSize (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.USER_SEARCH_LIMITS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.IProtoLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.IProtoLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.IProtoLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_limits.IProtoLimits.getMessageMaxLength (Runtime class dictionary)