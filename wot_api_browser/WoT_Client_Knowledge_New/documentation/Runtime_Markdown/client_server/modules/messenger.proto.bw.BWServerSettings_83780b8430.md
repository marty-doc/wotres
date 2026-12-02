# messenger.proto.bw.BWServerSettings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/messenger.proto.bw.BWServerSettings
- **Objects:** 7
- **Updated:** 2026-12-02 11:21:54

## Objects

### messenger.proto.bw.BWServerSettings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/BWServerSettings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BWServerSettings", 
    "IProtoSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.bw.BWServerSettings.BWServerSettings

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

### messenger.proto.bw.BWServerSettings.BWServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWServerSettings.BWServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.bw.BWServerSettings.IProtoSettings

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

### messenger.proto.bw.BWServerSettings.IProtoSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.bw.BWServerSettings.IProtoSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.proto.bw.BWServerSettings.IProtoSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWServerSettings.IProtoSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

## Relationships

- messenger.proto.bw.BWServerSettings.IProtoSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.BWServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.bw.BWServerSettings.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.bw.BWServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.bw.BWServerSettings.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.bw.BWServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.bw.BWServerSettings.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.bw.BWServerSettings.BWServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.bw.BWServerSettings.BWServerSettings - **DECLARES_METHOD** -> messenger.proto.bw.BWServerSettings.BWServerSettings.isEnabled (Runtime class dictionary)