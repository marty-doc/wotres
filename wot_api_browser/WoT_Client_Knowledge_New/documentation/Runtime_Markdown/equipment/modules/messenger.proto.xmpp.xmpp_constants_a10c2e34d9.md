# messenger.proto.xmpp.xmpp_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.xmpp_constants
- **Objects:** 26
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.proto.xmpp.xmpp_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/xmpp_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ANY_ITEM_LITERAL", 
    "CHANNEL_ERROR_ID", 
    "CHANNEL_ERROR_NAMES", 
    "CHANNEL_LIMIT", 
    "CONTACT_ERROR_ID", 
    "CONTACT_ERROR_NAMES", 
    "CONTACT_LIMIT", 
    "FORM_TYPE", 
    "IS_CHINA", 
    "IS_CLIENT", 
    "LIMIT_ERROR_ID", 
    "LIMIT_ERROR_NAMES", 
    "LOG_WARNING", 
    "MESSAGE_LIMIT", 
    "MUC_CREATION_ERROR", 
    "MUC_CREATION_ERROR_NAMES", 
    "MUC_STATUS", 
    "SERVICE_DISCO_FEATURE", 
    "USER_SEARCH_LIMITS", 
    "XMPP_BAN_COMPONENT", 
    "XMPP_ITEM_TYPE", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XMPP_MUC_USER_GUI_TYPE_OVERRIDE_TRIGGER", 
    "XMPP_MUC_USER_TEMPLATE_GROUPS", 
    "XMPP_MUC_USER_TYPE", 
    "XMPP_MUC_USER_TYPE_PRIORITY", 
    "_CHINA_USER_MESSAGE_COOLDOWN", 
    "_COOLDOWN_OFFSET", 
    "_DEFAULT_COOLDOWN", 
    "absolute_import", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.ANY_ITEM_LITERAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

all

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.CHANNEL_ERROR_ID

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

### messenger.proto.xmpp.xmpp_constants.CHANNEL_LIMIT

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

### messenger.proto.xmpp.xmpp_constants.CONTACT_ERROR_ID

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

### messenger.proto.xmpp.xmpp_constants.CONTACT_LIMIT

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

### messenger.proto.xmpp.xmpp_constants.FORM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CANCEL", 
    "FORM", 
    "RANGE", 
    "RESULT", 
    "SUBMIT", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.LIMIT_ERROR_ID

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

### messenger.proto.xmpp.xmpp_constants.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.MESSAGE_LIMIT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COOLDOWN", 
    "HISTORY_MAX_LEN", 
    "MESSAGE_MAX_SIZE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.MUC_CREATION_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LIMIT_COUNT", 
    "LIMIT_NAME", 
    "LIMIT_PASS", 
    "NAME_EXISTS", 
    "UNDEFINED", 
    "WRONG_SYMBOL", 
    "WRONG_WORD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.MUC_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CREATE_ROOM", 
    "INCLUDE_PRESENCE_STANZA", 
    "SELF_PRESENCE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.SERVICE_DISCO_FEATURE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MUC_PASSWORD_PROTECTED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.USER_SEARCH_LIMITS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "CLAN", 
    "PREBATTLE", 
    "PRIVATE", 
    "STANDARD", 
    "USER", 
    "_STRING_TO_BITMASK", 
    "fromString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT.fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.XMPP_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_ITEMS", 
    "EMPTY_ITEM", 
    "PERSISTENT_BLOCKING_LIST", 
    "ROSTER_BLOCK_ITEM", 
    "ROSTER_BLOCK_ITEMS", 
    "ROSTER_ITEM", 
    "ROSTER_ITEMS", 
    "ROSTER_LIST", 
    "SUB_PENDING", 
    "SUB_PENDING_ITEMS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.XMPP_MUC_CHANNEL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.XMPP_MUC_USER_GUI_TYPE_OVERRIDE_TRIGGER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.XMPP_MUC_USER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ADMIN", 
    "MEMBER", 
    "MODERATOR", 
    "NONE", 
    "OUTCAST", 
    "OWNER", 
    "PARTICIPANT", 
    "VISITOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants._CHINA_USER_MESSAGE_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants._COOLDOWN_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants._DEFAULT_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.xmpp_constants.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.proto.xmpp.xmpp_constants.MESSAGE_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.CONTACT_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.CHANNEL_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT - **DECLARES_METHOD** -> messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT.fromString (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_constants.LIMIT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.SERVICE_DISCO_FEATURE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.MUC_CREATION_ERROR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.FORM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_MUC_CHANNEL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.CHANNEL_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.CONTACT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.MUC_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.USER_SEARCH_LIMITS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_MUC_USER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)