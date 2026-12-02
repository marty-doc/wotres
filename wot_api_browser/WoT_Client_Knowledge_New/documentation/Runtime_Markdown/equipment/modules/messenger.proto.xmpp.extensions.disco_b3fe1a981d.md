# messenger.proto.xmpp.extensions.disco

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.extensions.disco
- **Objects:** 57
- **Updated:** 2026-12-02 11:22:00

## Objects

### messenger.proto.xmpp.extensions.disco

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/extensions/disco.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CreatedByElement", 
    "DiscoInfoExtension", 
    "DiscoInfoHandler", 
    "DiscoInfoQuery", 
    "FeatureElement", 
    "IQHandler", 
    "IQ_TYPE", 
    "Identity", 
    "IdentityElement", 
    "PyExtension", 
    "PyQuery", 
    "WgSharedExtension", 
    "_NS", 
    "_TAG", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.CreatedByElement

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

### messenger.proto.xmpp.extensions.disco.CreatedByElement.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.CreatedByElement"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.CreatedByElement.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.CreatedByElement"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.DiscoInfoExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_makeChildrenString", 
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.DiscoInfoExtension._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.DiscoInfoExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.DiscoInfoExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.DiscoInfoExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.DiscoInfoExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.DiscoInfoExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.DiscoInfoHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.shared_handlers.IQHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.DiscoInfoQuery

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

### messenger.proto.xmpp.extensions.disco.FeatureElement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDefaultData"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.FeatureElement.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.FeatureElement"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.IQHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.IQHandler.getFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.IQHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.IQ_TYPE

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

### messenger.proto.xmpp.extensions.disco.Identity

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Identity(name, category, type)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "category", 
    "name", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.Identity._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.Identity._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Identity object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.Identity._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Identity object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.Identity.category

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.Identity.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.Identity.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.disco.Identity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.IdentityElement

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

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.IdentityElement.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.IdentityElement"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.IdentityElement.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.IdentityElement"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension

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

### messenger.proto.xmpp.extensions.disco.PyExtension._addChildToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension._addSuffixToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension._getChildData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension._getChildTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension._getXPathAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension._makeAttributesString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.disco.PyExtension._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.getCData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.getChildCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.getXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.getXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.setAttribute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.disco.PyExtension.setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyExtension.setXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyQuery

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

### messenger.proto.xmpp.extensions.disco.PyQuery.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyQuery.getTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.PyQuery.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.WgSharedExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.WgSharedExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.WgSharedExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.WgSharedExtension.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.WgSharedExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco.WgSharedExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.disco.WgSharedExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.disco._NS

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

### messenger.proto.xmpp.extensions.disco._TAG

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

### messenger.proto.xmpp.extensions.disco.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.extensions.disco.PyQuery - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.WgSharedExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.WgSharedExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.WgSharedExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.WgSharedExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.WgSharedExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.WgSharedExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.WgSharedExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.DiscoInfoExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.DiscoInfoExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.DiscoInfoExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.DiscoInfoExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.DiscoInfoExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.DiscoInfoExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.DiscoInfoExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.IdentityElement - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.IdentityElement - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.IdentityElement.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.IdentityElement - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.IdentityElement.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco._NS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.FeatureElement - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.FeatureElement - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.FeatureElement.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco._TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.PyExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.IQHandler - **INHERITS** -> messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.IQHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.DiscoInfoQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.DiscoInfoHandler - **INHERITS** -> messenger.proto.xmpp.extensions.shared_handlers.IQHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.Identity - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.Identity - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.disco.Identity.category (Runtime property descriptor)
- messenger.proto.xmpp.extensions.disco.Identity - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.disco.Identity.name (Runtime property descriptor)
- messenger.proto.xmpp.extensions.disco.Identity - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.Identity._make (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.Identity - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.Identity._replace (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.Identity - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.Identity._asdict (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.Identity - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.disco.Identity.type (Runtime property descriptor)
- messenger.proto.xmpp.extensions.disco.CreatedByElement - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.disco.CreatedByElement - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.CreatedByElement.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.disco.CreatedByElement - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.disco.CreatedByElement.parseTag (Runtime class dictionary)