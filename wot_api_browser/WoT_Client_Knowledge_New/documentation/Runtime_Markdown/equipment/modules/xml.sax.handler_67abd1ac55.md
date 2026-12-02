# xml.sax.handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/xml.sax.handler
- **Objects:** 37
- **Updated:** 2026-12-02 11:23:50

## Objects

### xml.sax.handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/xml/sax/handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ContentHandler", 
    "DTDHandler", 
    "EntityResolver", 
    "ErrorHandler", 
    "all_features", 
    "all_properties", 
    "feature_external_ges", 
    "feature_external_pes", 
    "feature_namespace_prefixes", 
    "feature_namespaces", 
    "feature_string_interning", 
    "feature_validation", 
    "property_declaration_handler", 
    "property_dom_node", 
    "property_encoding", 
    "property_interning_dict", 
    "property_lexical_handler", 
    "property_xml_string", 
    "version"
  ]
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler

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

### xml.sax.handler.ContentHandler.characters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.endDocument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.endElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.endElementNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, qname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.endPrefixMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.ignorableWhitespace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, whitespace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.processingInstruction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, XML and Game Configuration

### xml.sax.handler.ContentHandler.setDocumentLocator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, locator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.skippedEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.startDocument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.startElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.startElementNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, qname, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ContentHandler.startPrefixMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix, uri)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ContentHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.DTDHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "notationDecl", 
    "unparsedEntityDecl"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.DTDHandler.notationDecl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, publicId, systemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.DTDHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.DTDHandler.unparsedEntityDecl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, publicId, systemId, ndata)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.DTDHandler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, XML and Game Configuration

### xml.sax.handler.EntityResolver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "resolveEntity"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, XML and Game Configuration

### xml.sax.handler.EntityResolver.resolveEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, publicId, systemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.EntityResolver"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, XML and Game Configuration

### xml.sax.handler.ErrorHandler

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

### xml.sax.handler.ErrorHandler.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ErrorHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ErrorHandler.fatalError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ErrorHandler"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.ErrorHandler.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax.handler.ErrorHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, XML and Game Configuration

### xml.sax.handler.feature_external_ges

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/features/external-general-entities

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.feature_external_pes

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/features/external-parameter-entities

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.feature_namespace_prefixes

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/features/namespace-prefixes

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.feature_namespaces

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/features/namespaces

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.feature_string_interning

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/features/string-interning

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.feature_validation

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/features/validation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Security and Validation, XML and Game Configuration

### xml.sax.handler.property_declaration_handler

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/properties/declaration-handler

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.property_dom_node

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/properties/dom-node

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** XML and Game Configuration, Events and Handlers

### xml.sax.handler.property_encoding

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://www.python.org/sax/properties/encoding

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.property_interning_dict

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://www.python.org/sax/properties/interning-dict

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.property_lexical_handler

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/properties/lexical-handler

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.property_xml_string

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

http://xml.org/sax/properties/xml-string

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

### xml.sax.handler.version

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0beta

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, XML and Game Configuration

## Relationships

- xml.sax.handler.ErrorHandler - **DECLARES_METHOD** -> xml.sax.handler.ErrorHandler.warning (Runtime class dictionary)
- xml.sax.handler.ErrorHandler - **DECLARES_METHOD** -> xml.sax.handler.ErrorHandler.fatalError (Runtime class dictionary)
- xml.sax.handler.ErrorHandler - **DECLARES_METHOD** -> xml.sax.handler.ErrorHandler.error (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.startPrefixMapping (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.skippedEntity (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.endPrefixMapping (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.endElementNS (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.processingInstruction (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.endElement (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.startElement (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.setDocumentLocator (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.startDocument (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.startElementNS (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.characters (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.endDocument (Runtime class dictionary)
- xml.sax.handler.ContentHandler - **DECLARES_METHOD** -> xml.sax.handler.ContentHandler.ignorableWhitespace (Runtime class dictionary)
- xml.sax.handler.DTDHandler - **DECLARES_METHOD** -> xml.sax.handler.DTDHandler.notationDecl (Runtime class dictionary)
- xml.sax.handler.DTDHandler - **DECLARES_METHOD** -> xml.sax.handler.DTDHandler.unparsedEntityDecl (Runtime class dictionary)
- xml.sax.handler.EntityResolver - **DECLARES_METHOD** -> xml.sax.handler.EntityResolver.resolveEntity (Runtime class dictionary)