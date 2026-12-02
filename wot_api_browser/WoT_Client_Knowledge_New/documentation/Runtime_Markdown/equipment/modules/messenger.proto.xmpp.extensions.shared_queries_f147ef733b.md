# messenger.proto.xmpp.extensions.shared_queries

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.extensions.shared_queries
- **Objects:** 22
- **Updated:** 2026-12-02 11:22:01

## Objects

### messenger.proto.xmpp.extensions.shared_queries

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/extensions/shared_queries.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MessageQuery", 
    "PresenceQuery", 
    "PyQuery", 
    "WgClientExtension", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.MessageQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_body", 
    "getBody"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.MessageQuery.getBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.MessageQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getStatus", 
    "isMucNsUsed", 
    "setArenaGuiLabel", 
    "setGameServerHost", 
    "setIgrID", 
    "setIgrRoomID"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.isMucNsUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setArenaGuiLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setGameServerHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setIgrID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, igrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setIgrRoomID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, igrRoomID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PresenceQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PyQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ext", 
    "_to", 
    "_type", 
    "getTag", 
    "getTo", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PyQuery.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PyQuery.getTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.PyQuery.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag", 
    "setArenaGuiLabel", 
    "setGameServerHost", 
    "setIgrID", 
    "setIgrRoomID"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setArenaGuiLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setGameServerHost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setIgrID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, igrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setIgrRoomID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, igrRoomID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.shared_queries.WgClientExtension"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Social Features and Communication

## Relationships

- messenger.proto.xmpp.extensions.shared_queries.MessageQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_queries.MessageQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.MessageQuery.getBody (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PyQuery - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_queries.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setArenaGuiLabel (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setGameServerHost (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setIgrRoomID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.WgClientExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.WgClientExtension.setIgrID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setArenaGuiLabel (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setGameServerHost (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.getStatus (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setIgrRoomID (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.isMucNsUsed (Runtime class dictionary)
- messenger.proto.xmpp.extensions.shared_queries.PresenceQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.shared_queries.PresenceQuery.setIgrID (Runtime class dictionary)