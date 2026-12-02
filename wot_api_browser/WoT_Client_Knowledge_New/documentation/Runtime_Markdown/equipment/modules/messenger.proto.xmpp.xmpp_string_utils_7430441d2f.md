# messenger.proto.xmpp.xmpp_string_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.xmpp_string_utils
- **Objects:** 26
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.proto.xmpp.xmpp_string_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/xmpp_string_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CHANNEL_ERROR_ID", 
    "CHANNEL_LIMIT", 
    "CONTACT_ERROR_ID", 
    "CONTACT_LIMIT", 
    "ClientChannelError", 
    "ClientContactError", 
    "ClientIntLimitError", 
    "LIMIT_ERROR_ID", 
    "ResourcePrep", 
    "XmppStringPrepError", 
    "absolute_import", 
    "range", 
    "unicode_from_utf8", 
    "validateContactNote", 
    "validateRosterItemGroup", 
    "validateUserRoomName", 
    "validateUserRoomPwd", 
    "validateUserRoomPwdPair"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.CHANNEL_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NAME_ALREADY_EXISTS", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "PASSWORDS_NOT_EQUALS", 
    "PASSWORD_EMPTY", 
    "PASSWORD_INVALID", 
    "RETYPE_EMPTY", 
    "RETYPE_INVALID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.CHANNEL_LIMIT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MAX_SEARCH_RESULTS", 
    "NAME_MAX_CHARS_COUNT", 
    "NAME_MIN_CHARS_COUNT", 
    "PWD_MAX_CHARS_COUNT", 
    "PWD_MIN_CHARS_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.CONTACT_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BLOCK_ITEM_EXISTS", 
    "BLOCK_ITEM_NOT_FOUND", 
    "CONTACT_ITEM_NOT_FOUND", 
    "FRIENDSHIP_APPROVED", 
    "FRIENDSHIP_CANCELED", 
    "FRIENDSHIP_RQ_PROCESS", 
    "GROUP_EMPTY", 
    "GROUP_EXISTS", 
    "GROUP_INVALID_NAME", 
    "GROUP_NOT_FOUND", 
    "MUTED_ITEM_NOT_FOUND", 
    "NOTE_EMPTY", 
    "NOTE_NOT_FOUND", 
    "ROSTER_ITEM_EXISTS", 
    "ROSTER_ITEM_NOT_FOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.CONTACT_LIMIT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BLOCK_MAX_COUNT", 
    "GROUPS_MAX_COUNT", 
    "GROUP_MAX_LENGTH", 
    "GROUP_MIN_LENGTH", 
    "NOTES_PER_PAGE", 
    "NOTE_MAX_CHARS_COUNT", 
    "NOTE_MIN_CHARS_COUNT", 
    "ROSTER_MAX_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.ClientChannelError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.ClientChannelError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.ClientChannelError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.ClientContactError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.xmpp_string_utils.ClientContactError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.ClientContactError"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.LIMIT_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CHANNEL_INVALID_LENGTH", 
    "GROUP_INVALID_LENGTH", 
    "MAX_BLOCK_ITEMS", 
    "MAX_GROUP", 
    "MAX_ROSTER_ITEMS", 
    "NOTE_INVALID_LENGTH", 
    "PWD_INVALID_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.XmppStringPrepError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.validateContactNote

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (note)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Security and Validation

### messenger.proto.xmpp.xmpp_string_utils.validateRosterItemGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking, Security and Validation, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.validateUserRoomName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.validateUserRoomPwd

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation, Social Features and Communication

### messenger.proto.xmpp.xmpp_string_utils.validateUserRoomPwdPair

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (password, retype)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation, Social Features and Communication

## Relationships

- messenger.proto.xmpp.xmpp_string_utils.CONTACT_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.CHANNEL_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.CONTACT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.ClientChannelError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.ClientChannelError - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_utils.ClientChannelError.createError (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.XmppStringPrepError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.ClientContactError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.ClientContactError - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_utils.ClientContactError.createError (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.LIMIT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.CHANNEL_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.range - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_utils.range.count (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.range - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_utils.range.index (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.range - **DECLARES_PROPERTY** -> messenger.proto.xmpp.xmpp_string_utils.range.stop (Runtime property descriptor)
- messenger.proto.xmpp.xmpp_string_utils.range - **DECLARES_PROPERTY** -> messenger.proto.xmpp.xmpp_string_utils.range.start (Runtime property descriptor)
- messenger.proto.xmpp.xmpp_string_utils.range - **DECLARES_PROPERTY** -> messenger.proto.xmpp.xmpp_string_utils.range.step (Runtime property descriptor)
- messenger.proto.xmpp.xmpp_string_utils.range - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_utils.range._newrange__getitem_slice (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError.createError (Runtime class dictionary)