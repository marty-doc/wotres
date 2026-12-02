# markupbase

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/markupbase
- **Objects:** 18
- **Updated:** 2026-12-02 11:21:43

## Objects

### markupbase

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/markupbase.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ParserBase", 
    "_commentclose", 
    "_declname_match", 
    "_declstringlit_match", 
    "_markedsectionclose", 
    "_msmarkedsectionclose"
  ]
}

### markupbase.ParserBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_decl_otherchars", 
    "_parse_doctype_attlist", 
    "_parse_doctype_element", 
    "_parse_doctype_entity", 
    "_parse_doctype_notation", 
    "_parse_doctype_subset", 
    "_scan_name", 
    "error", 
    "getpos", 
    "parse_comment", 
    "parse_declaration", 
    "parse_marked_section", 
    "reset", 
    "unknown_decl", 
    "updatepos"
  ], 
  "bases": []
}

### markupbase.ParserBase._parse_doctype_attlist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, declstartpos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase._parse_doctype_element

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, declstartpos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase._parse_doctype_entity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, declstartpos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### markupbase.ParserBase._parse_doctype_notation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, declstartpos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase._parse_doctype_subset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, declstartpos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase._scan_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, declstartpos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase.getpos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase.parse_comment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase.parse_declaration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase.parse_marked_section

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### markupbase.ParserBase.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase.unknown_decl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase.ParserBase.updatepos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, j)

**Attributes and Metadata (JSON):**

{
  "owner_class": "markupbase.ParserBase"
}

### markupbase._declname_match

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### markupbase._declstringlit_match

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase.reset (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase.parse_marked_section (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase._parse_doctype_notation (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase.getpos (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase._parse_doctype_element (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase.parse_comment (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase._scan_name (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase.parse_declaration (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase.updatepos (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase._parse_doctype_subset (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase._parse_doctype_entity (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase.error (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase._parse_doctype_attlist (Runtime class dictionary)
- markupbase.ParserBase - **DECLARES_METHOD** -> markupbase.ParserBase.unknown_decl (Runtime class dictionary)