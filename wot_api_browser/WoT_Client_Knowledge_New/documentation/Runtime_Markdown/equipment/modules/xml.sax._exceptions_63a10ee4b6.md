# xml.sax._exceptions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/xml.sax._exceptions
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:50

## Objects

### xml.sax._exceptions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/xml/sax/_exceptions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "SAXException", 
    "SAXNotRecognizedException", 
    "SAXNotSupportedException", 
    "SAXParseException", 
    "SAXReaderNotAvailable"
  ]
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax._exceptions.SAXException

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

### xml.sax._exceptions.SAXException.getException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax._exceptions.SAXException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax._exceptions.SAXException.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax._exceptions.SAXException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax._exceptions.SAXNotRecognizedException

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

### xml.sax._exceptions.SAXNotSupportedException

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

### xml.sax._exceptions.SAXParseException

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

### xml.sax._exceptions.SAXParseException.getColumnNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax._exceptions.SAXParseException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax._exceptions.SAXParseException.getLineNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax._exceptions.SAXParseException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax._exceptions.SAXParseException.getPublicId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax._exceptions.SAXParseException"
}

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

### xml.sax._exceptions.SAXParseException.getSystemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml.sax._exceptions.SAXParseException"
}

**Additional Topics:** Logging and Diagnostics, Platform and System Integration, XML and Game Configuration

### xml.sax._exceptions.SAXReaderNotAvailable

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

**Additional Topics:** Logging and Diagnostics, XML and Game Configuration

## Relationships

- xml.sax._exceptions.SAXReaderNotAvailable - **INHERITS** -> xml.sax._exceptions.SAXNotSupportedException (Runtime class __bases__)
- xml.sax._exceptions.SAXParseException - **INHERITS** -> xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax._exceptions.SAXParseException - **DECLARES_METHOD** -> xml.sax._exceptions.SAXParseException.getPublicId (Runtime class dictionary)
- xml.sax._exceptions.SAXParseException - **DECLARES_METHOD** -> xml.sax._exceptions.SAXParseException.getLineNumber (Runtime class dictionary)
- xml.sax._exceptions.SAXParseException - **DECLARES_METHOD** -> xml.sax._exceptions.SAXParseException.getColumnNumber (Runtime class dictionary)
- xml.sax._exceptions.SAXParseException - **DECLARES_METHOD** -> xml.sax._exceptions.SAXParseException.getSystemId (Runtime class dictionary)
- xml.sax._exceptions.SAXException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- xml.sax._exceptions.SAXException - **DECLARES_METHOD** -> xml.sax._exceptions.SAXException.getMessage (Runtime class dictionary)
- xml.sax._exceptions.SAXException - **DECLARES_METHOD** -> xml.sax._exceptions.SAXException.getException (Runtime class dictionary)
- xml.sax._exceptions.SAXNotRecognizedException - **INHERITS** -> xml.sax._exceptions.SAXException (Runtime class __bases__)
- xml.sax._exceptions.SAXNotSupportedException - **INHERITS** -> xml.sax._exceptions.SAXException (Runtime class __bases__)