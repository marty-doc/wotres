# messenger.proto.xmpp.extensions.contact_note

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.extensions.contact_note
- **Objects:** 66
- **Updated:** 2026-12-02 11:22:00

## Objects

### messenger.proto.xmpp.extensions.contact_note

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/extensions/contact_note.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "IQHandler", 
    "IQ_TYPE", 
    "NoteID", 
    "NoteItem", 
    "NoteList", 
    "NoteQuery", 
    "NoteText", 
    "NotesListHandler", 
    "NotesListQuery", 
    "PyExtension", 
    "PyQuery", 
    "RemoveNoteQuery", 
    "RemoveNotesQuery", 
    "ResultSet", 
    "RqResultSet", 
    "SetNoteQuery", 
    "SetNotesQuery", 
    "_NS", 
    "_TAG", 
    "absolute_import", 
    "basestring", 
    "html", 
    "long"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.IQHandler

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

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.contact_note.IQHandler.getFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.IQHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.contact_note.IQ_TYPE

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

### messenger.proto.xmpp.extensions.contact_note.NoteID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_dbID", 
    "_makeChildrenString", 
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteID._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteID.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteID.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteItem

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

### messenger.proto.xmpp.extensions.contact_note.NoteItem.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteItem.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteItem"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getXPathAttr", 
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteList._getXPathAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteList"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.contact_note.NoteList.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteList"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteList.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteList"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteQuery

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

### messenger.proto.xmpp.extensions.contact_note.NoteQuery.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteQuery.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.NoteText

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_makeChildrenString", 
    "_text", 
    "getDefaultData", 
    "getTag", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.extensions.contact_note.NoteText._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteText"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.extensions.contact_note.NoteText.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteText"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.extensions.contact_note.NoteText.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteText"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.extensions.contact_note.NoteText.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.NoteText"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.extensions.contact_note.NotesListHandler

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

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.extensions.contact_note.NotesListQuery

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

### messenger.proto.xmpp.extensions.contact_note.PyExtension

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

### messenger.proto.xmpp.extensions.contact_note.PyExtension._addChildToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.contact_note.PyExtension._addSuffixToXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.contact_note.PyExtension._getChildData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension._getChildTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension._getXPathAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.contact_note.PyExtension._makeAttributesString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.contact_note.PyExtension._makeChildrenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getCData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getChildCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getXPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.extensions.contact_note.PyExtension.getXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.setAttribute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.proto.xmpp.extensions.contact_note.PyExtension.setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyExtension.setXmlNs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyQuery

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

### messenger.proto.xmpp.extensions.contact_note.PyQuery.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyQuery.getTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.PyQuery.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.PyQuery"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.RemoveNoteQuery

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

### messenger.proto.xmpp.extensions.contact_note.RemoveNotesQuery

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

### messenger.proto.xmpp.extensions.contact_note.ResultSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_converter", 
    "clear", 
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.ResultSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.ResultSet"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.ResultSet.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.ResultSet"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.ResultSet.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.ResultSet"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.RqResultSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.rsm.ResultSet"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.RqResultSet.getTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.RqResultSet"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.SetNoteQuery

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

### messenger.proto.xmpp.extensions.contact_note.SetNotesQuery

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

### messenger.proto.xmpp.extensions.contact_note._NS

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

### messenger.proto.xmpp.extensions.contact_note._TAG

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

### messenger.proto.xmpp.extensions.contact_note.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.extensions.contact_note.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.extensions.contact_note.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.long"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.extensions.contact_note.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.extensions.contact_note.long"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.extensions.contact_note.RemoveNoteQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteItem - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteItem - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteItem.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteItem - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteItem.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NotesListQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.ResultSet - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.ResultSet - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.ResultSet.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.ResultSet - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.ResultSet.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.ResultSet - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.ResultSet.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note._TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension._getChildData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension._addChildToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension._makeAttributesString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.getChildCount (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.getCData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension._getChildTags (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.getXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.getName (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.setAttribute (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.setXmlNs (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.getXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.getChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension._addSuffixToXPath (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.setChild (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyExtension.clear (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.SetNotesQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteID - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteID - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteID._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteID - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteID.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteID - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteID.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.RemoveNotesQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.PyQuery - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyQuery.getTo (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyQuery.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.PyQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.PyQuery.getType (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteText - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteText - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteText._makeChildrenString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteText - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteText.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteText - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteText.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteText - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteText.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note._NS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note - **IMPORTS** -> helpers.html (Runtime module namespace reference)
- messenger.proto.xmpp.extensions.contact_note.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.long - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.long.conjugate (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.long - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.long.bit_length (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.RqResultSet - **INHERITS** -> messenger.proto.xmpp.extensions.rsm.ResultSet (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.RqResultSet - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.RqResultSet.getTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteQuery.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteQuery - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteQuery.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.IQHandler - **INHERITS** -> messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.IQHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteList - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.NoteList - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteList.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteList - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteList._getXPathAttr (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NoteList - **DECLARES_METHOD** -> messenger.proto.xmpp.extensions.contact_note.NoteList.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.extensions.contact_note.NotesListHandler - **INHERITS** -> messenger.proto.xmpp.extensions.shared_handlers.IQHandler (Runtime class __bases__)
- messenger.proto.xmpp.extensions.contact_note.SetNoteQuery - **INHERITS** -> messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)