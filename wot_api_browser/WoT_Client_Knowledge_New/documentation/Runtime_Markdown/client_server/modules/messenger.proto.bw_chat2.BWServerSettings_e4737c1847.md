# messenger.proto.bw_chat2.BWServerSettings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/messenger.proto.bw_chat2.BWServerSettings
- **Objects:** 7
- **Updated:** 2026-12-02 11:21:56

## Objects

### messenger.proto.bw_chat2.BWServerSettings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/BWServerSettings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BWServerSettings", 
    "IProtoSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.BWServerSettings.BWServerSettings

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.BWServerSettings.BWServerSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWServerSettings.BWServerSettings"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.BWServerSettings.IProtoSettings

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWServerSettings.IProtoSettings"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWServerSettings.IProtoSettings"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWServerSettings.IProtoSettings"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- messenger.proto.bw_chat2.BWServerSettings.IProtoSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.BWServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.BWServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.BWServerSettings.IProtoSettings - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.bw_chat2.BWServerSettings.BWServerSettings - **INHERITS** -> messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.bw_chat2.BWServerSettings.BWServerSettings - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWServerSettings.BWServerSettings.isEnabled (Runtime class dictionary)