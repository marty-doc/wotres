# messenger.proto.bw.limits

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw.limits
- **Objects:** 18
- **Updated:** 2026-12-02 11:21:55

## Objects

### messenger.proto.bw.limits

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/limits.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleLimits", 
    "CHANNEL_LIMIT", 
    "CHAT_MESSAGE_MAX_LENGTH", 
    "CHAT_MESSAGE_MAX_LENGTH_IN_BATTLE", 
    "IProtoLimits", 
    "LobbyLimits", 
    "MESSAGES_HISTORY_MAX_LEN", 
    "SoftException", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.BattleLimits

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

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.bw.limits.BattleLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.BattleLimits"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.bw.limits.BattleLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.BattleLimits"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.bw.limits.BattleLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.BattleLimits"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.bw.limits.CHANNEL_LIMIT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "NAME_MAX_LENGTH", 
    "NAME_MIN_LENGTH", 
    "PWD_MAX_LENGTH", 
    "PWD_MIN_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.CHAT_MESSAGE_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1024

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.CHAT_MESSAGE_MAX_LENGTH_IN_BATTLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

140

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw.limits.IProtoLimits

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

### messenger.proto.bw.limits.IProtoLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.IProtoLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.IProtoLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.IProtoLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.LobbyLimits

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

### messenger.proto.bw.limits.LobbyLimits.getBroadcastCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.LobbyLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.LobbyLimits.getHistoryMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.LobbyLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.LobbyLimits.getMessageMaxLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.limits.LobbyLimits"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.MESSAGES_HISTORY_MAX_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.limits.SoftException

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

## Relationships

- messenger.proto.bw.limits.BattleLimits - **INHERITS** -> messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw.limits.BattleLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.BattleLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw.limits.BattleLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.BattleLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.BattleLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.BattleLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.LobbyLimits - **INHERITS** -> messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw.limits.LobbyLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.LobbyLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw.limits.LobbyLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.LobbyLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.LobbyLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.LobbyLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.CHANNEL_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.limits.IProtoLimits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.IProtoLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw.limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.IProtoLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.IProtoLimits - **DECLARES_METHOD** -> messenger.proto.bw.limits.IProtoLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)