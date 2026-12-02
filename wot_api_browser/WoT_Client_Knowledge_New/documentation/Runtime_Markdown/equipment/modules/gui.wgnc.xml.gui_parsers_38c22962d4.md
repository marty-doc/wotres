# gui.wgnc.xml.gui_parsers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.xml.gui_parsers
- **Objects:** 31
- **Updated:** 2026-12-02 11:18:06

## Objects

### gui.wgnc.xml.gui_parsers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/xml/gui_parsers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "GUIItemsParser_v2", 
    "LOG_WARNING", 
    "ParsersCollection", 
    "SectionParser", 
    "WGNC_POP_UP_PRIORITIES", 
    "_BrowserParser", 
    "_ButtonsParser", 
    "_GUIActionsParser", 
    "_GUIItemsParser", 
    "_PollParser", 
    "_PopUpParser", 
    "_WindowParser", 
    "formatText", 
    "gui_items"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers.GUIItemsParser_v2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.wgnc.xml.gui_parsers._GUIItemsParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, XML and Game Configuration

### gui.wgnc.xml.gui_parsers.ParsersCollection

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

### gui.wgnc.xml.gui_parsers.ParsersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers.ParsersCollection"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers.ParsersCollection.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers.ParsersCollection"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers.SectionParser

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

### gui.wgnc.xml.gui_parsers.SectionParser._readString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.gui_parsers.SectionParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.gui_parsers.SectionParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.gui_parsers._BrowserParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._BrowserParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._BrowserParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._BrowserParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._BrowserParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._ButtonsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._ButtonsParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._ButtonsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._ButtonsParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._ButtonsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._GUIActionsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._GUIActionsParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIActionsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._GUIActionsParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIActionsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._GUIItemsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.ParsersCollection"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._GUIItemsParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIItemsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._GUIItemsParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._GUIItemsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._PollParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.gui_parsers._WindowParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._PollParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._PollParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._PopUpParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._PopUpParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._PopUpParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._PopUpParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._PopUpParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._WindowParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_itemClass", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._WindowParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._WindowParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers._WindowParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.gui_parsers._WindowParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.gui_parsers.formatText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, XML and Game Configuration

## Relationships

- gui.wgnc.xml.gui_parsers.ParsersCollection - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers.ParsersCollection - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers.ParsersCollection.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.ParsersCollection - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers.ParsersCollection.clear (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.SectionParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers.SectionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers.SectionParser._readString (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers.SectionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._GUIItemsParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.ParsersCollection (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._GUIItemsParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._GUIItemsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._GUIItemsParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._GUIItemsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers - **IMPORTS** -> gui.wgnc.gui_items (Runtime module namespace reference)
- gui.wgnc.xml.gui_parsers._ButtonsParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._ButtonsParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._ButtonsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._ButtonsParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._ButtonsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers.GUIItemsParser_v2 - **INHERITS** -> gui.wgnc.xml.gui_parsers._GUIItemsParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._PopUpParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._PopUpParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._PopUpParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._PopUpParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._PopUpParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._WindowParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._WindowParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._WindowParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._WindowParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._WindowParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._BrowserParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._BrowserParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._BrowserParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._BrowserParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._BrowserParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._GUIActionsParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._GUIActionsParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._GUIActionsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._GUIActionsParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._GUIActionsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.gui_parsers._PollParser - **INHERITS** -> gui.wgnc.xml.gui_parsers._WindowParser (Runtime class __bases__)
- gui.wgnc.xml.gui_parsers._PollParser - **DECLARES_METHOD** -> gui.wgnc.xml.gui_parsers._PollParser.getTagName (Runtime class dictionary)