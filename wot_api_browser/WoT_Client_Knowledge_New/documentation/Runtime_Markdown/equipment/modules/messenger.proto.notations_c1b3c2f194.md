# messenger.proto.notations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.notations
- **Objects:** 8
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.notations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/notations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LOG_NOTE", 
    "PROTO_TYPE_NAMES", 
    "_profile", 
    "absolute_import", 
    "contacts", 
    "g_settings"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.notations.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.notations._profile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isEnabled", 
    "log"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.notations._profile.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.notations._profile"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.notations._profile.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.notations._profile"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.notations.contacts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isEnabled", 
    "log"
  ], 
  "bases": [
    "messenger.proto.notations._profile"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.notations.contacts.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.notations.contacts"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.notations.contacts.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.notations.contacts"
}

**Additional Topics:** Social Features and Communication, Logging and Diagnostics

## Relationships

- messenger.proto.notations._profile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.notations._profile - **DECLARES_METHOD** -> messenger.proto.notations._profile.log (Runtime class dictionary)
- messenger.proto.notations._profile - **DECLARES_METHOD** -> messenger.proto.notations._profile.isEnabled (Runtime class dictionary)
- messenger.proto.notations.contacts - **INHERITS** -> messenger.proto.notations._profile (Runtime class __bases__)
- messenger.proto.notations.contacts - **DECLARES_METHOD** -> messenger.proto.notations.contacts.isEnabled (Runtime class dictionary)
- messenger.proto.notations.contacts - **DECLARES_METHOD** -> messenger.proto.notations.contacts.log (Runtime class dictionary)