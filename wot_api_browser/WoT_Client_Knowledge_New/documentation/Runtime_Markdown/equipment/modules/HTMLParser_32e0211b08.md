# HTMLParser

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/HTMLParser
- **Objects:** 28
- **Updated:** 2026-12-02 10:56:54

## Objects

### HTMLParser

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/HTMLParser.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "HTMLParseError", 
    "HTMLParser", 
    "attrfind", 
    "charref", 
    "commentclose", 
    "endendtag", 
    "endtagfind", 
    "entityref", 
    "incomplete", 
    "interesting_normal", 
    "locatestarttagend", 
    "markupbase", 
    "piclose", 
    "re", 
    "starttagopen", 
    "tagfind", 
    "tagfind_tolerant"
  ]
}

### HTMLParser.HTMLParseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### HTMLParser.HTMLParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "CDATA_CONTENT_ELEMENTS", 
    "_HTMLParser__starttag_text", 
    "check_for_whole_start_tag", 
    "clear_cdata_mode", 
    "close", 
    "entitydefs", 
    "error", 
    "feed", 
    "get_starttag_text", 
    "goahead", 
    "handle_charref", 
    "handle_comment", 
    "handle_data", 
    "handle_decl", 
    "handle_endtag", 
    "handle_entityref", 
    "handle_pi", 
    "handle_startendtag", 
    "handle_starttag", 
    "parse_bogus_comment", 
    "parse_endtag", 
    "parse_html_declaration", 
    "parse_pi", 
    "parse_starttag", 
    "reset", 
    "set_cdata_mode", 
    "unescape", 
    "unknown_decl"
  ], 
  "bases": [
    "markupbase.ParserBase"
  ]
}

### HTMLParser.HTMLParser.check_for_whole_start_tag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.clear_cdata_mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

**Additional Topics:** Battle Modes and Scenarios

### HTMLParser.HTMLParser.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.feed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.get_starttag_text

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

**Additional Topics:** Localization and Text

### HTMLParser.HTMLParser.goahead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.handle_charref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.handle_comment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.handle_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.handle_decl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.handle_endtag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.handle_entityref

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### HTMLParser.HTMLParser.handle_pi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.handle_startendtag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.handle_starttag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, attrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.parse_bogus_comment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.parse_endtag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.parse_html_declaration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.parse_pi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.parse_starttag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.set_cdata_mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

**Additional Topics:** Battle Modes and Scenarios

### HTMLParser.HTMLParser.unescape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

### HTMLParser.HTMLParser.unknown_decl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HTMLParser.HTMLParser"
}

## Relationships

- HTMLParser.HTMLParseError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- HTMLParser - **IMPORTS** -> re (Runtime module namespace reference)
- HTMLParser - **IMPORTS** -> markupbase (Runtime module namespace reference)
- HTMLParser.HTMLParser - **INHERITS** -> markupbase.ParserBase (Runtime class __bases__)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.feed (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.parse_html_declaration (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_endtag (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_startendtag (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_charref (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.parse_starttag (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.parse_endtag (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.parse_pi (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_entityref (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_pi (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.close (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_comment (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_starttag (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.goahead (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.reset (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.parse_bogus_comment (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.unescape (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.set_cdata_mode (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.unknown_decl (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.get_starttag_text (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.check_for_whole_start_tag (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_decl (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.error (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.clear_cdata_mode (Runtime class dictionary)
- HTMLParser.HTMLParser - **DECLARES_METHOD** -> HTMLParser.HTMLParser.handle_data (Runtime class dictionary)