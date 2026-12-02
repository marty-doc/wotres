# messenger.doc_loaders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/messenger.doc_loaders
- **Objects:** 7
- **Updated:** 2026-12-02 11:21:43

## Objects

### messenger.doc_loaders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/doc_loaders/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "MESSENGER_XML_FILE_PATH", 
    "ResMgr", 
    "XMLCtx", 
    "XMLError", 
    "_LOADERS", 
    "_xml_helpers", 
    "absolute_import", 
    "colors_schemes", 
    "html_templates", 
    "load", 
    "settings_set", 
    "user_prefs"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.MESSENGER_XML_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/messenger.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Social Features and Communication

### messenger.doc_loaders.XMLCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next", 
    "prev"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.XMLCtx.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.XMLCtx"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.XMLCtx.prev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders.XMLCtx"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.XMLError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.load

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (messengerSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- messenger.doc_loaders.XMLCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.XMLCtx - **DECLARES_METHOD** -> messenger.doc_loaders.XMLCtx.prev (Runtime class dictionary)
- messenger.doc_loaders.XMLCtx - **DECLARES_METHOD** -> messenger.doc_loaders.XMLCtx.next (Runtime class dictionary)
- messenger.doc_loaders - **IMPORTS** -> messenger.doc_loaders.settings_set (Runtime module namespace reference)
- messenger.doc_loaders.XMLError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- messenger.doc_loaders - **IMPORTS** -> messenger.doc_loaders.user_prefs (Runtime module namespace reference)
- messenger.doc_loaders - **IMPORTS** -> messenger.doc_loaders.html_templates (Runtime module namespace reference)
- messenger.doc_loaders - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- messenger.doc_loaders - **IMPORTS** -> messenger.doc_loaders.colors_schemes (Runtime module namespace reference)
- messenger.doc_loaders - **IMPORTS** -> messenger.doc_loaders._xml_helpers (Runtime module namespace reference)