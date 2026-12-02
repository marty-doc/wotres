# messenger.proto.migration.plugin

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.migration.plugin
- **Objects:** 20
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.migration.plugin

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/migration/plugin.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IProtoPlugin", 
    "MigrationPlugin", 
    "PROTO_TYPE", 
    "absolute_import", 
    "contacts", 
    "g_messengerEvents", 
    "g_settings", 
    "messages", 
    "weakref"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

**Additional Topics:** Replays and Battle Recording, Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.IProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.IProtoPlugin"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_MigrationPlugin__bw2Proto", 
    "_MigrationPlugin__bwProto", 
    "_MigrationPlugin__contacts", 
    "_MigrationPlugin__messages", 
    "_MigrationPlugin__onPluginConnected", 
    "_MigrationPlugin__onPluginDisconnected", 
    "_MigrationPlugin__xmppProto", 
    "clear", 
    "connect", 
    "contacts", 
    "disconnect", 
    "isConnected", 
    "messages"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin._MigrationPlugin__onPluginConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin._MigrationPlugin__onPluginDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin.contacts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.MigrationPlugin.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.plugin.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.plugin.PROTO_TYPE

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

## Relationships

- messenger.proto.migration.plugin.MigrationPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.migration.plugin.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.MigrationPlugin.disconnect (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin - **DECLARES_PROPERTY** -> messenger.proto.migration.plugin.MigrationPlugin.contacts (Runtime property descriptor)
- messenger.proto.migration.plugin.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.MigrationPlugin.clear (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin - **DECLARES_PROPERTY** -> messenger.proto.migration.plugin.MigrationPlugin.messages (Runtime property descriptor)
- messenger.proto.migration.plugin.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.MigrationPlugin.isConnected (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.MigrationPlugin._MigrationPlugin__onPluginConnected (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.MigrationPlugin.connect (Runtime class dictionary)
- messenger.proto.migration.plugin.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.MigrationPlugin._MigrationPlugin__onPluginDisconnected (Runtime class dictionary)
- messenger.proto.migration.plugin - **IMPORTS** -> messenger.proto.migration.contacts (Runtime module namespace reference)
- messenger.proto.migration.plugin.IProtoPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.migration.plugin.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.migration.plugin.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.migration.plugin - **IMPORTS** -> messenger.proto.migration.messages (Runtime module namespace reference)
- messenger.proto.migration.plugin - **IMPORTS** -> weakref (Runtime module namespace reference)
- messenger.proto.migration.plugin.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)