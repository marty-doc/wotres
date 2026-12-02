# messenger.proto.migration

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.migration
- **Objects:** 12
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.migration

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/migration/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MigrationPlugin", 
    "MigrationServerSettings", 
    "absolute_import", 
    "contacts", 
    "messages", 
    "plugin", 
    "proxy"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationPlugin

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

### messenger.proto.migration.MigrationPlugin._MigrationPlugin__onPluginConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationPlugin._MigrationPlugin__onPluginDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationPlugin.contacts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationPlugin.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.MigrationPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.migration.MigrationServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.migration.MigrationServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

## Relationships

- messenger.proto.migration.MigrationPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.migration.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.MigrationPlugin.disconnect (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin - **DECLARES_PROPERTY** -> messenger.proto.migration.MigrationPlugin.contacts (Runtime property descriptor)
- messenger.proto.migration.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.MigrationPlugin.clear (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin - **DECLARES_PROPERTY** -> messenger.proto.migration.MigrationPlugin.messages (Runtime property descriptor)
- messenger.proto.migration.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.MigrationPlugin.isConnected (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.MigrationPlugin._MigrationPlugin__onPluginConnected (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.MigrationPlugin.connect (Runtime class dictionary)
- messenger.proto.migration.MigrationPlugin - **DECLARES_METHOD** -> messenger.proto.migration.MigrationPlugin._MigrationPlugin__onPluginDisconnected (Runtime class dictionary)
- messenger.proto.migration - **IMPORTS** -> messenger.proto.migration.plugin (Runtime module namespace reference)
- messenger.proto.migration.MigrationServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.migration.MigrationServerSettings - **DECLARES_METHOD** -> messenger.proto.migration.MigrationServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.migration - **IMPORTS** -> messenger.proto.migration.contacts (Runtime module namespace reference)
- messenger.proto.migration - **IMPORTS** -> messenger.proto.migration.messages (Runtime module namespace reference)
- messenger.proto.migration - **IMPORTS** -> messenger.proto.migration.proxy (Runtime module namespace reference)