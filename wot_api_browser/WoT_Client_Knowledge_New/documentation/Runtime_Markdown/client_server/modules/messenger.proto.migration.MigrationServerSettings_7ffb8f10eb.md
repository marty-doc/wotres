# messenger.proto.migration.MigrationServerSettings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/messenger.proto.migration.MigrationServerSettings
- **Objects:** 7
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.migration.MigrationServerSettings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/migration/MigrationServerSettings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IProtoSettings", 
    "MigrationServerSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.migration.MigrationServerSettings.IProtoSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.migration.MigrationServerSettings.IProtoSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.migration.MigrationServerSettings.IProtoSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.migration.MigrationServerSettings.IProtoSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.migration.MigrationServerSettings.MigrationServerSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.migration.MigrationServerSettings.MigrationServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.MigrationServerSettings.MigrationServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

## Relationships

- messenger.proto.migration.MigrationServerSettings.IProtoSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.MigrationServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.migration.MigrationServerSettings.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.migration.MigrationServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.migration.MigrationServerSettings.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.migration.MigrationServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.migration.MigrationServerSettings.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.migration.MigrationServerSettings.MigrationServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.migration.MigrationServerSettings.MigrationServerSettings - **DECLARES_METHOD** -> messenger.proto.migration.MigrationServerSettings.MigrationServerSettings.isEnabled (Runtime class dictionary)