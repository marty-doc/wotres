# xml.sax

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/xml.sax
- **Objects:** 47
- **Updated:** 2026-12-02 11:23:50

## Objects

### xml.sax

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/xml/sax/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ContentHandler", 
    "ErrorHandler", 
    "InputSource", 
    "SAXException", 
    "SAXNotRecognizedException", 
    "SAXNotSupportedException", 
    "SAXParseException", 
    "SAXReaderNotAvailable", 
    "_create_parser", 
    "_exceptions", 
    "_false", 
    "_key", 
    "default_parser_list", 
    "expatreader", 
    "handler", 
    "make_parser", 
    "parse", 
    "parseString", 
    "saxutils", 
    "xmlreader"
  ]
}

**Additional Topics:** XML and Game Configuration

### xml.sax.ContentHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "characters", 
    "endDocument", 
    "endElement", 
    "endElementNS", 
    "endPrefixMapping", 
    "ignorableWhitespace", 
    "processingInstruction", 
    "setDocumentLocator", 
    "skippedEntity", 
    "startDocument", 
    "startElement", 
    "startElementNS", 
    "startPrefixMapping"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.characters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.endDocument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.endElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.endElementNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, qname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.endPrefixMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.ignorableWhitespace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, whitespace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.processingInstruction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, XML and Game Configuration

### xml.sax.ContentHandler.setDocumentLocator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, locator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.skippedEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.startDocument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.startElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.startElementNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, qname, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ContentHandler.startPrefixMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix, uri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ErrorHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "error", 
    "fatalError", 
    "warning"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ErrorHandler.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ErrorHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ErrorHandler.fatalError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ErrorHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.ErrorHandler.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.ErrorHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, XML and Game Configuration

### xml.sax.InputSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getByteStream", 
    "getCharacterStream", 
    "getEncoding", 
    "getPublicId", 
    "getSystemId", 
    "setByteStream", 
    "setCharacterStream", 
    "setEncoding", 
    "setPublicId", 
    "setSystemId"
  ], 
  "bases": []
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.getByteStream

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.getCharacterStream

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.getEncoding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.getPublicId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.getSystemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, Platform and System Integration, XML and Game Configuration

### xml.sax.InputSource.setByteStream

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bytefile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.setCharacterStream

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, charfile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.setEncoding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, encoding)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.setPublicId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, public_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### xml.sax.InputSource.setSystemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, system_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.InputSource"
}

**Additional Topics:** Controls and Input, Platform and System Integration, XML and Game Configuration

### xml.sax.SAXException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getException", 
    "getMessage"
  ], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXException.getException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.SAXException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXException.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.SAXException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXNotRecognizedException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "xml.sax._exceptions.SAXException"
  ]
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXNotSupportedException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "xml.sax._exceptions.SAXException"
  ]
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXParseException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getColumnNumber", 
    "getLineNumber", 
    "getPublicId", 
    "getSystemId"
  ], 
  "bases": [
    "xml.sax._exceptions.SAXException"
  ]
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXParseException.getColumnNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.SAXParseException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXParseException.getLineNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.SAXParseException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXParseException.getPublicId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.SAXParseException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax.SAXParseException.getSystemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.SAXParseException"
}

**Additional Topics:** Logging and Diagnostics, Platform and System Integration, XML and Game Configuration

### xml.sax.SAXReaderNotAvailable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "xml.sax._exceptions.SAXNotSupportedException"
  ]
}

**Additional Topics:** XML and Game Configuration

### xml.sax._create_parser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parser_name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### xml.sax._false

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** XML and Game Configuration

### xml.sax._key

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

python.xml.sax.parser

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** XML and Game Configuration

### xml.sax.make_parser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parser_list=[])

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### xml.sax.parse

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### xml.sax.parseString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

## Relationships

- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.startPrefixMapping (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.skippedEntity (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.endPrefixMapping (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.endElementNS (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.processingInstruction (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.endElement (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.startElement (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.setDocumentLocator (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.startDocument (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.startElementNS (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.characters (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.endDocument (Runtime class dictionary)
- xml.sax.ContentHandler - **DECLARES_METHOD** -> xml.sax.ContentHandler.ignorableWhitespace (Runtime class dictionary)
- xml.sax.SAXNotRecognizedException - **INHERITS** -> xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax - **IMPORTS** -> xml.sax.saxutils (Runtime module namespace reference)
- xml.sax - **IMPORTS** -> xml.sax.expatreader (Runtime module namespace reference)
- xml.sax.ErrorHandler - **DECLARES_METHOD** -> xml.sax.ErrorHandler.warning (Runtime class dictionary)
- xml.sax.ErrorHandler - **DECLARES_METHOD** -> xml.sax.ErrorHandler.fatalError (Runtime class dictionary)
- xml.sax.ErrorHandler - **DECLARES_METHOD** -> xml.sax.ErrorHandler.error (Runtime class dictionary)
- xml.sax.SAXParseException - **INHERITS** -> xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax.SAXParseException - **DECLARES_METHOD** -> xml.sax.SAXParseException.getPublicId (Runtime class dictionary)
- xml.sax.SAXParseException - **DECLARES_METHOD** -> xml.sax.SAXParseException.getLineNumber (Runtime class dictionary)
- xml.sax.SAXParseException - **DECLARES_METHOD** -> xml.sax.SAXParseException.getColumnNumber (Runtime class dictionary)
- xml.sax.SAXParseException - **DECLARES_METHOD** -> xml.sax.SAXParseException.getSystemId (Runtime class dictionary)
- xml.sax.SAXNotSupportedException - **INHERITS** -> xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax - **IMPORTS** -> xml.sax._exceptions (Runtime module namespace reference)
- xml.sax.SAXReaderNotAvailable - **INHERITS** -> xml.sax._exceptions.SAXNotSupportedException (Runtime class __bases__)
- xml.sax - **IMPORTS** -> xml.sax.xmlreader (Runtime module namespace reference)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.getPublicId (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.setEncoding (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.setPublicId (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.getEncoding (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.getCharacterStream (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.setSystemId (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.getSystemId (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.setCharacterStream (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.setByteStream (Runtime class dictionary)
- xml.sax.InputSource - **DECLARES_METHOD** -> xml.sax.InputSource.getByteStream (Runtime class dictionary)
- xml.sax - **IMPORTS** -> xml.sax.handler (Runtime module namespace reference)
- xml.sax.SAXException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- xml.sax.SAXException - **DECLARES_METHOD** -> xml.sax.SAXException.getMessage (Runtime class dictionary)
- xml.sax.SAXException - **DECLARES_METHOD** -> xml.sax.SAXException.getException (Runtime class dictionary)