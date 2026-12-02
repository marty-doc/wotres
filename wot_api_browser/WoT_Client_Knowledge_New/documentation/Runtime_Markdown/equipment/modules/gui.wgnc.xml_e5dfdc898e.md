# gui.wgnc.xml

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.xml
- **Objects:** 8
- **Updated:** 2026-12-02 11:18:05

## Objects

### gui.wgnc.xml

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/xml/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ParseError", 
    "ResMgr", 
    "_NotificationParser", 
    "_PARSER_BY_VER", 
    "_parse", 
    "actions_parsers", 
    "format_by_tags", 
    "fromSection", 
    "fromString", 
    "gui_parsers", 
    "proxy_data_parsers", 
    "shared_parsers"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.ParseError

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

### gui.wgnc.xml._NotificationParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_actionsParser", 
    "_guiParser", 
    "_proxyDataParser", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml._NotificationParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml._NotificationParser"
}

**Additional Topics:** User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml._NotificationParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml._NotificationParser"
}

**Additional Topics:** User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml._parse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.fromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.fromString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xml)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration

## Relationships

- gui.wgnc.xml - **IMPORTS** -> gui.wgnc.xml.proxy_data_parsers (Runtime module namespace reference)
- gui.wgnc.xml - **IMPORTS** -> gui.wgnc.xml.shared_parsers (Runtime module namespace reference)
- gui.wgnc.xml - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.wgnc.xml.ParseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.xml._NotificationParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml._NotificationParser - **DECLARES_METHOD** -> gui.wgnc.xml._NotificationParser.parse (Runtime class dictionary)
- gui.wgnc.xml._NotificationParser - **DECLARES_METHOD** -> gui.wgnc.xml._NotificationParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml - **IMPORTS** -> gui.wgnc.xml.gui_parsers (Runtime module namespace reference)
- gui.wgnc.xml - **IMPORTS** -> gui.wgnc.xml.actions_parsers (Runtime module namespace reference)
- gui.wgnc.xml - **IMPORTS** -> gui.wgnc.xml.format_by_tags (Runtime module namespace reference)