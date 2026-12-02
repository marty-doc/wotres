# messenger.proto.xmpp.extensions.dataform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.extensions.dataform
- **Objects:** 43
- **Updated:** 2026-12-02 11:22:00

## Objects

### messenger.proto.xmpp.extensions.dataform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/extensions/dataform.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DataForm", 
    "FORM_TYPE", 
    "Field", 
    "FieldElement", 
    "PyExtension", 
    "SimpleExtension", 
    "_NS", 
    "_TAG", 
    "absolute_import", 
    "findFirst", 
    "namedtuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.DataForm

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

### messenger.proto.xmpp.extensions.dataform.DataForm.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.DataForm"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.DataForm.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.DataForm"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.DataForm.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.DataForm"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.FORM_TYPE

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

### messenger.proto.xmpp.extensions.dataform.Field

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Field(type, var, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "type", 
    "value", 
    "var"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.Field._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.Field._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Field object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.Field._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Field object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.Field.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.dataform.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.Field.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.dataform.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.Field.var

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.extensions.dataform.Field"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.FieldElement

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

### messenger.proto.xmpp.extensions.dataform.FieldElement.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.FieldElement"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.FieldElement.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.FieldElement"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension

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

### messenger.proto.xmpp.extensions.dataform.PyExtension._addChildToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension._addSuffixToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension._getChildData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension._getChildTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension._getXPathAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension._makeAttributesString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.dataform.PyExtension._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.getCData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.getChildCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.getXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.getXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.setAttribute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.dataform.PyExtension.setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.PyExtension.setXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.SimpleExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_makeChildrenString", 
    "_value"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.SimpleExtension._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.dataform.SimpleExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform._NS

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

### messenger.proto.xmpp.extensions.dataform._TAG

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

### messenger.proto.xmpp.extensions.dataform.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.dataform.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.extensions.dataform.SimpleExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.dataform.SimpleExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.SimpleExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform._NS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.dataform._TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.FieldElement - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.dataform.FieldElement - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.FieldElement.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.FieldElement - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.FieldElement.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.Field - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.extensions.dataform.Field - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.Field._make (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.Field - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.dataform.Field.value (Runtime property descriptor)
- messenger.proto.xmpp.extensions.dataform.Field - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.Field._replace (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.Field - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.Field._asdict (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.Field - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.dataform.Field.var (Runtime property descriptor)
- messenger.proto.xmpp.extensions.dataform.Field - **DECLARES_PROPERTY** -> messenger.proto.xmpp.extensions.dataform.Field.type (Runtime property descriptor)
- messenger.proto.xmpp.extensions.dataform.DataForm - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.dataform.DataForm - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.DataForm.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.DataForm - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.DataForm.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.DataForm - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.dataform.DataForm.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.dataform.FORM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)