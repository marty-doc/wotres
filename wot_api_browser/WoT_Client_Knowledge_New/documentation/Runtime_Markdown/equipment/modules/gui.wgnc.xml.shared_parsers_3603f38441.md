# gui.wgnc.xml.shared_parsers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.xml.shared_parsers
- **Objects:** 10
- **Updated:** 2026-12-02 11:18:07

## Objects

### gui.wgnc.xml.shared_parsers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/xml/shared_parsers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LOG_WARNING", 
    "ParseError", 
    "ParsersCollection", 
    "SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.shared_parsers.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, XML and Game Configuration

### gui.wgnc.xml.shared_parsers.ParseError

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

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.shared_parsers.ParsersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_parsers", 
    "clear", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.shared_parsers.ParsersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.shared_parsers.ParsersCollection"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.shared_parsers.ParsersCollection.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.shared_parsers.ParsersCollection"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.shared_parsers.SectionParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readString", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.shared_parsers.SectionParser._readString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.shared_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.shared_parsers.SectionParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.shared_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.shared_parsers.SectionParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.shared_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

## Relationships

- gui.wgnc.xml.shared_parsers.ParsersCollection - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.shared_parsers.ParsersCollection - **DECLARES_METHOD** -> gui.wgnc.xml.shared_parsers.ParsersCollection.parse (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.ParsersCollection - **DECLARES_METHOD** -> gui.wgnc.xml.shared_parsers.ParsersCollection.clear (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.SectionParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.shared_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.shared_parsers.SectionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.shared_parsers.SectionParser._readString (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.shared_parsers.SectionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.shared_parsers.ParseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)