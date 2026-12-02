# messenger.proto.shared_messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.shared_messages
- **Objects:** 10
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.shared_messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/shared_messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "ClientActionMessage", 
    "ClientActionTemplateMessage", 
    "IChatMessage", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_messages.ACTION_MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_messages.ClientActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.shared_messages.ClientActionMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_messages.ClientActionMessage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.shared_messages.ClientActionMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_messages.ClientActionMessage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.shared_messages.ClientActionMessage.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_messages.ClientActionMessage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.shared_messages.ClientActionTemplateMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getTemplateKey"
  ], 
  "bases": [
    "messenger.proto.shared_messages.ClientActionMessage"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.shared_messages.ClientActionTemplateMessage.getTemplateKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_messages.ClientActionTemplateMessage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.shared_messages.IChatMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.shared_messages.IChatMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.shared_messages.IChatMessage"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.shared_messages.IChatMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.shared_messages.IChatMessage - **DECLARES_METHOD** -> messenger.proto.shared_messages.IChatMessage.getMessage (Runtime class dictionary)
- messenger.proto.shared_messages.ClientActionTemplateMessage - **INHERITS** -> messenger.proto.shared_messages.ClientActionMessage (Runtime class __bases__)
- messenger.proto.shared_messages.ClientActionTemplateMessage - **DECLARES_METHOD** -> messenger.proto.shared_messages.ClientActionTemplateMessage.getTemplateKey (Runtime class dictionary)
- messenger.proto.shared_messages.ClientActionMessage - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- messenger.proto.shared_messages.ClientActionMessage - **DECLARES_METHOD** -> messenger.proto.shared_messages.ClientActionMessage.getMessage (Runtime class dictionary)
- messenger.proto.shared_messages.ClientActionMessage - **DECLARES_METHOD** -> messenger.proto.shared_messages.ClientActionMessage.setMessage (Runtime class dictionary)
- messenger.proto.shared_messages.ClientActionMessage - **DECLARES_METHOD** -> messenger.proto.shared_messages.ClientActionMessage.getType (Runtime class dictionary)
- messenger.proto.shared_messages.ACTION_MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)