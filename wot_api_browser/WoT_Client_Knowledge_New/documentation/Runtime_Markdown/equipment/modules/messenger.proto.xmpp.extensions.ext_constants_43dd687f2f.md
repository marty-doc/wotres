# messenger.proto.xmpp.extensions.ext_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.extensions.ext_constants
- **Objects:** 3
- **Updated:** 2026-12-02 11:22:01

## Objects

### messenger.proto.xmpp.extensions.ext_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/extensions/ext_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "XML_NAME_SPACE", 
    "XML_TAG_NAME"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.ext_constants.XML_NAME_SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BLOCKING_CMD", 
    "CHAT_STATES", 
    "DATA_FORMS", 
    "DELAY", 
    "DISCO_INFO", 
    "DISCO_ITEMS", 
    "MUC_OWNER", 
    "PING", 
    "RESULT_SET_MANAGEMENT", 
    "STANZA_ERROR", 
    "WG_CLIENT", 
    "WG_DISCO_ITEMS", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_ROOMS", 
    "WG_PRIVATE_HISTORY", 
    "WG_SPA_RESOLVER", 
    "WG_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.ext_constants.XML_TAG_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_LIST", 
    "CREATED_BY", 
    "CRITERION", 
    "DELAY", 
    "ERROR", 
    "FEATURE", 
    "FIELD", 
    "FILTER", 
    "IDENTITY", 
    "ITEM", 
    "LIST", 
    "MESSAGE", 
    "PING", 
    "QUERY", 
    "SET", 
    "UNBLOCK_ITEM", 
    "VALUE", 
    "WG_CLIENT", 
    "WG_EXTENSION", 
    "WG_EXTENSION_EXTRA", 
    "WG_MESSAGE_ID", 
    "WG_MUC_PRIVILEGES", 
    "WG_NICKNAME_PREFIX_SEARCH", 
    "WG_PRIVATE_HISTORY", 
    "X"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.extensions.ext_constants.XML_TAG_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.ext_constants.XML_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)