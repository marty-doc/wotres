# messenger.proto.migration.messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.migration.messages
- **Objects:** 23
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.migration.messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/migration/messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BWMessagesManagerProxy", 
    "JID", 
    "MessagesManagerProxy", 
    "MigrationProxy", 
    "XMPPMessagesManagerProxy", 
    "absolute_import", 
    "bw_chat_string_utils", 
    "g_messengerEvents", 
    "xmpp_string_utils"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.BWMessagesManagerProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "createUserRoom", 
    "getSearchUserRoomsProcessor", 
    "getUserRoomValidator", 
    "joinToUserRoom"
  ], 
  "bases": [
    "messenger.proto.migration.messages.MessagesManagerProxy"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.BWMessagesManagerProxy.createUserRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.BWMessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.BWMessagesManagerProxy.getSearchUserRoomsProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.BWMessagesManagerProxy"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.migration.messages.BWMessagesManagerProxy.getUserRoomValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.BWMessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.BWMessagesManagerProxy.joinToUserRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.BWMessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.JID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_resource", 
    "getBareJID", 
    "getResource", 
    "setJID", 
    "setResource"
  ], 
  "bases": [
    "messenger.proto.xmpp.jid.BareJID"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.JID.getBareJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.JID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.JID.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.JID"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.migration.messages.JID.setJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.JID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.JID.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.JID"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### messenger.proto.migration.messages.MessagesManagerProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "createUserRoom", 
    "getSearchUserRoomsProcessor", 
    "getUserRoomValidator", 
    "joinToUserRoom"
  ], 
  "bases": [
    "messenger.proto.migration.proxy.MigrationProxy"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.MessagesManagerProxy.createUserRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.MessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.MessagesManagerProxy.getSearchUserRoomsProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.MessagesManagerProxy"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.migration.messages.MessagesManagerProxy.getUserRoomValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.MessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.MessagesManagerProxy.joinToUserRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.MessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.MigrationProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_proto", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.MigrationProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.MigrationProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.XMPPMessagesManagerProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "createUserRoom", 
    "getSearchUserRoomsProcessor", 
    "getUserRoomValidator", 
    "joinToUserRoom"
  ], 
  "bases": [
    "messenger.proto.migration.messages.MessagesManagerProxy"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.XMPPMessagesManagerProxy.createUserRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.XMPPMessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.XMPPMessagesManagerProxy.getSearchUserRoomsProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.XMPPMessagesManagerProxy"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.migration.messages.XMPPMessagesManagerProxy.getUserRoomValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.XMPPMessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.messages.XMPPMessagesManagerProxy.joinToUserRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.messages.XMPPMessagesManagerProxy"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.migration.messages.MigrationProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.messages.MigrationProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.MigrationProxy.clear (Runtime class dictionary)
- messenger.proto.migration.messages.BWMessagesManagerProxy - **INHERITS** -> messenger.proto.migration.messages.MessagesManagerProxy (Runtime class __bases__)
- messenger.proto.migration.messages.BWMessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.BWMessagesManagerProxy.joinToUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.BWMessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.BWMessagesManagerProxy.getSearchUserRoomsProcessor (Runtime class dictionary)
- messenger.proto.migration.messages.BWMessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.BWMessagesManagerProxy.getUserRoomValidator (Runtime class dictionary)
- messenger.proto.migration.messages.BWMessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.BWMessagesManagerProxy.createUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.MessagesManagerProxy - **INHERITS** -> messenger.proto.migration.proxy.MigrationProxy (Runtime class __bases__)
- messenger.proto.migration.messages.MessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.MessagesManagerProxy.joinToUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.MessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.MessagesManagerProxy.getSearchUserRoomsProcessor (Runtime class dictionary)
- messenger.proto.migration.messages.MessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.MessagesManagerProxy.getUserRoomValidator (Runtime class dictionary)
- messenger.proto.migration.messages.MessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.MessagesManagerProxy.createUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages - **IMPORTS** -> messenger.proto.xmpp.xmpp_string_utils (Runtime module namespace reference)
- messenger.proto.migration.messages.JID - **INHERITS** -> messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.migration.messages.JID - **DECLARES_METHOD** -> messenger.proto.migration.messages.JID.getResource (Runtime class dictionary)
- messenger.proto.migration.messages.JID - **DECLARES_METHOD** -> messenger.proto.migration.messages.JID.getBareJID (Runtime class dictionary)
- messenger.proto.migration.messages.JID - **DECLARES_METHOD** -> messenger.proto.migration.messages.JID.setResource (Runtime class dictionary)
- messenger.proto.migration.messages.JID - **DECLARES_METHOD** -> messenger.proto.migration.messages.JID.setJID (Runtime class dictionary)
- messenger.proto.migration.messages - **IMPORTS** -> messenger.proto.bw.bw_chat_string_utils (Runtime module namespace reference)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy - **INHERITS** -> messenger.proto.migration.messages.MessagesManagerProxy (Runtime class __bases__)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.XMPPMessagesManagerProxy.joinToUserRoom (Runtime class dictionary)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.XMPPMessagesManagerProxy.getSearchUserRoomsProcessor (Runtime class dictionary)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.XMPPMessagesManagerProxy.getUserRoomValidator (Runtime class dictionary)
- messenger.proto.migration.messages.XMPPMessagesManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.messages.XMPPMessagesManagerProxy.createUserRoom (Runtime class dictionary)