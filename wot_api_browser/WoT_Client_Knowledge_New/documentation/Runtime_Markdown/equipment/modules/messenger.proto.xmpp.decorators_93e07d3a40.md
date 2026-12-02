# messenger.proto.xmpp.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.decorators
- **Objects:** 25
- **Updated:** 2026-12-02 11:22:00

## Objects

### messenger.proto.xmpp.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CLIENT_ERROR_ID", 
    "ClientError", 
    "ClientHolder", 
    "LOG_WARNING", 
    "QUERY_SIGN", 
    "_QUERY_OPT_SIGNS", 
    "_QUERY_SIGN_VALIDATORS", 
    "_validateAccountName", 
    "_validateDatabaseID", 
    "_validateGroupName", 
    "_validateNoteText", 
    "_validateOptionalGroupName", 
    "_validateShadowMode", 
    "absolute_import", 
    "local_query", 
    "validateAccountName", 
    "xmpp_query", 
    "xmpp_string_utils"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.CLIENT_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_error", 
    "_kwargs", 
    "createError", 
    "getErrorID", 
    "getErrorName", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.ClientError"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientError.getErrorID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.ClientError"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientError.getErrorName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.ClientError"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.ClientError"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_clearClient", 
    "_client", 
    "_setClient", 
    "client"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientHolder._clearClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientHolder._client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientHolder._setClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.ClientHolder.client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.QUERY_SIGN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_NAME", 
    "DATABASE_ID", 
    "GROUP_NAME", 
    "NOTE_TEXT", 
    "OPT_GROUP_NAME", 
    "SHADOW_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators._validateAccountName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.decorators._validateDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dbID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.decorators._validateGroupName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.decorators._validateNoteText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (note)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Python API and Object Model, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.decorators._validateOptionalGroupName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.decorators._validateShadowMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.decorators.local_query

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_sign", 
    "_validate"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.local_query._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.local_query"
}

**Additional Topics:** Python API and Object Model, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.decorators.validateAccountName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.decorators.xmpp_query

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "messenger.proto.xmpp.decorators.local_query"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.decorators.xmpp_query._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.decorators.xmpp_query"
}

**Additional Topics:** Python API and Object Model, Security and Validation, Social Features and Communication

## Relationships

- messenger.proto.xmpp.decorators.ClientHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.decorators.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.decorators.QUERY_SIGN - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.decorators - **IMPORTS** -> messenger.proto.xmpp.xmpp_string_utils (Runtime module namespace reference)
- messenger.proto.xmpp.decorators.ClientError - **INHERITS** -> messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.decorators.ClientError - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.ClientError.getErrorID (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientError - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.ClientError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientError - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.ClientError.getErrorName (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientError - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.ClientError.createError (Runtime class dictionary)
- messenger.proto.xmpp.decorators.local_query - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.decorators.local_query - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.local_query._validate (Runtime class dictionary)
- messenger.proto.xmpp.decorators.CLIENT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.decorators.xmpp_query - **INHERITS** -> messenger.proto.xmpp.decorators.local_query (Runtime class __bases__)
- messenger.proto.xmpp.decorators.xmpp_query - **DECLARES_METHOD** -> messenger.proto.xmpp.decorators.xmpp_query._validate (Runtime class dictionary)