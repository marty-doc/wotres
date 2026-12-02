# messenger.proto.bw_chat2.limits

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2.limits
- **Objects:** 21
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.bw_chat2.limits

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/limits.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ArenaLimits", 
    "FindUserLimits", 
    "IProtoLimits", 
    "MESSENGER_LIMITS", 
    "SoftException", 
    "UnitLimits", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.ArenaLimits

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

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.limits.ArenaLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.ArenaLimits"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.limits.ArenaLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.ArenaLimits"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.limits.ArenaLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.ArenaLimits"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.limits.FindUserLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMaxResultSize", 
    "getMessageMaxLength", 
    "getRequestCooldown"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoLimits"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.FindUserLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.FindUserLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.FindUserLimits.getMaxResultSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.FindUserLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.FindUserLimits.getRequestCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.limits.IProtoLimits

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

### messenger.proto.bw_chat2.limits.IProtoLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.IProtoLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.IProtoLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.MESSENGER_LIMITS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Social Features and Communication, Logging and Diagnostics

### messenger.proto.bw_chat2.limits.UnitLimits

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

### messenger.proto.bw_chat2.limits.UnitLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.UnitLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.UnitLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.UnitLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.limits.UnitLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.limits.UnitLimits"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.bw_chat2.limits.ArenaLimits - **INHERITS** -> messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw_chat2.limits.ArenaLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.ArenaLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.ArenaLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.ArenaLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.ArenaLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.ArenaLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits - **INHERITS** -> messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw_chat2.limits.FindUserLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.FindUserLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.FindUserLimits.getMaxResultSize (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.FindUserLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.FindUserLimits.getRequestCooldown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.FindUserLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.UnitLimits - **INHERITS** -> messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw_chat2.limits.UnitLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.UnitLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.UnitLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.UnitLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.UnitLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.UnitLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.IProtoLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.IProtoLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.IProtoLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.bw_chat2.limits.IProtoLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)