# messenger.proto.xmpp.extensions.blocking_cmd

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.extensions.blocking_cmd
- **Objects:** 44
- **Updated:** 2026-12-02 11:22:00

## Objects

### messenger.proto.xmpp.extensions.blocking_cmd

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/extensions/blocking_cmd.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BlockItemHandler", 
    "BlockItemQuery", 
    "BlockListHandler", 
    "BlockListQuery", 
    "ContactItemExtension", 
    "IQChildHandler", 
    "IQ_TYPE", 
    "PyExtension", 
    "PyQuery", 
    "UnblockItemHandler", 
    "UnblockItemQuery", 
    "_NS", 
    "_TAG", 
    "_createBlockItemExt", 
    "_createBlockListExt", 
    "_createUnblockItemExt", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.BlockItemHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.BlockItemQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.BlockListHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.BlockListQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_index", 
    "getFilterString", 
    "handleTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler.getFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler.handleTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.IQ_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_addChildToXPath", 
    "_addSuffixToXPath", 
    "_attributes", 
    "_children", 
    "_getChildData", 
    "_getChildTags", 
    "_getXPathAttr", 
    "_makeAttributesString", 
    "_makeChildrenString", 
    "_name", 
    "clear", 
    "getCData", 
    "getChild", 
    "getChildCount", 
    "getDefaultData", 
    "getName", 
    "getTag", 
    "getXPath", 
    "getXmlNs", 
    "parseTag", 
    "setAttribute", 
    "setChild", 
    "setXmlNs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._addChildToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._addSuffixToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getChildData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getChildTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getXPathAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._makeAttributesString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getCData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getChildCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setAttribute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ext", 
    "_to", 
    "_type", 
    "getTag", 
    "getTo", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.blocking_cmd.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.UnblockItemHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd.UnblockItemQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd._NS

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

### messenger.proto.xmpp.extensions.blocking_cmd._TAG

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

### messenger.proto.xmpp.extensions.blocking_cmd._createBlockItemExt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (jid=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd._createBlockListExt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.proto.xmpp.extensions.blocking_cmd._createUnblockItemExt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (jid=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.extensions.blocking_cmd.PyQuery - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.UnblockItemHandler - **INHERITS** -> messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.BlockItemHandler - **INHERITS** -> messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.ContactItemExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd._NS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.UnblockItemQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd._TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.BlockListHandler - **INHERITS** -> messenger.proto.xmpp.extensions.shared_handlers.IQChildHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler - **INHERITS** -> messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.IQChildHandler.handleTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.BlockListQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.BlockItemQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.blocking_cmd.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.blocking_cmd.PyExtension.clear (Runtime class dictionary)