# gui.wgnc.xml.actions_parsers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.xml.actions_parsers
- **Objects:** 31
- **Updated:** 2026-12-02 11:18:05

## Objects

### gui.wgnc.xml.actions_parsers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/xml/actions_parsers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionsParser_v2", 
    "ParseError", 
    "ParsersCollection", 
    "SectionParser", 
    "_ActionsParser", 
    "_BrowseActionParser", 
    "_CallbackActionParser", 
    "_CustomActionsParser", 
    "_OpenWindowParser", 
    "_ReplaceButtonsAction", 
    "actions", 
    "parseSize", 
    "resource_helper", 
    "typing"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers.ActionsParser_v2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.wgnc.xml.actions_parsers._ActionsParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers.ParseError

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

### gui.wgnc.xml.actions_parsers.ParsersCollection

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

### gui.wgnc.xml.actions_parsers.ParsersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers.ParsersCollection"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers.ParsersCollection.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers.ParsersCollection"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers.SectionParser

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

### gui.wgnc.xml.actions_parsers.SectionParser._readString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.actions_parsers.SectionParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.actions_parsers.SectionParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.actions_parsers._ActionsParser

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

### gui.wgnc.xml.actions_parsers._ActionsParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._ActionsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._ActionsParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._ActionsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._BrowseActionParser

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

### gui.wgnc.xml.actions_parsers._BrowseActionParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._BrowseActionParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._BrowseActionParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._BrowseActionParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._CallbackActionParser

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

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._CallbackActionParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._CallbackActionParser"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._CallbackActionParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._CallbackActionParser"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._CustomActionsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CustomActionsParser__getKeyName", 
    "_CustomActionsParser__parse", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._CustomActionsParser._CustomActionsParser__getKeyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._CustomActionsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._CustomActionsParser._CustomActionsParser__parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._CustomActionsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._CustomActionsParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._CustomActionsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._CustomActionsParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._CustomActionsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._OpenWindowParser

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

### gui.wgnc.xml.actions_parsers._OpenWindowParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._OpenWindowParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._OpenWindowParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._OpenWindowParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._ReplaceButtonsAction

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

### gui.wgnc.xml.actions_parsers._ReplaceButtonsAction.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._ReplaceButtonsAction"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers._ReplaceButtonsAction.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.actions_parsers._ReplaceButtonsAction"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.actions_parsers.parseSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sizeStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration

## Relationships

- gui.wgnc.xml.actions_parsers.ParsersCollection - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers.ParsersCollection - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers.ParsersCollection.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.ParsersCollection - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers.ParsersCollection.clear (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.ActionsParser_v2 - **INHERITS** -> gui.wgnc.xml.actions_parsers._ActionsParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._ReplaceButtonsAction - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._ReplaceButtonsAction - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._ReplaceButtonsAction.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._ReplaceButtonsAction - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._ReplaceButtonsAction.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CallbackActionParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._CallbackActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._CallbackActionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CallbackActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._CallbackActionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.SectionParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers.SectionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers.SectionParser._readString (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers.SectionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._ActionsParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.ParsersCollection (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._ActionsParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._ActionsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._ActionsParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._ActionsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._OpenWindowParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._OpenWindowParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._OpenWindowParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._OpenWindowParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._OpenWindowParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers - **IMPORTS** -> gui.wgnc.actions (Runtime module namespace reference)
- gui.wgnc.xml.actions_parsers.ParseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._CustomActionsParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._CustomActionsParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._CustomActionsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CustomActionsParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._CustomActionsParser._CustomActionsParser__parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CustomActionsParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._CustomActionsParser._CustomActionsParser__getKeyName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._CustomActionsParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._CustomActionsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers - **IMPORTS** -> resource_helper (Runtime module namespace reference)
- gui.wgnc.xml.actions_parsers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.wgnc.xml.actions_parsers._BrowseActionParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.actions_parsers._BrowseActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._BrowseActionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.actions_parsers._BrowseActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.actions_parsers._BrowseActionParser.getTagName (Runtime class dictionary)