# messenger.doc_loaders._xml_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/messenger.doc_loaders._xml_helpers
- **Objects:** 18
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.doc_loaders._xml_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/doc_loaders/_xml_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "SoftException", 
    "XMLCtx", 
    "XMLError", 
    "_convertVector3ToRGB", 
    "absolute_import", 
    "html_translation", 
    "readFloatItem", 
    "readI18nStringItem", 
    "readIntItem", 
    "readItem", 
    "readNoEmptyI18nStr", 
    "readNoEmptyStr", 
    "readRGB", 
    "readRGBItem", 
    "readStringItem", 
    "readUnicodeItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### messenger.doc_loaders._xml_helpers.XMLCtx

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

### messenger.doc_loaders._xml_helpers.XMLCtx.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders._xml_helpers.XMLCtx"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.XMLCtx.prev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.doc_loaders._xml_helpers.XMLCtx"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.XMLError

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

### messenger.doc_loaders._xml_helpers._convertVector3ToRGB

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, rgb, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.html_translation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readFloatItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readI18nStringItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readIntItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readNoEmptyI18nStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, name, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readNoEmptyStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, name, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readRGB

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, name, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readRGBItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readStringItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders._xml_helpers.readUnicodeItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

## Relationships

- messenger.doc_loaders._xml_helpers.XMLCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders._xml_helpers.XMLCtx - **DECLARES_METHOD** -> messenger.doc_loaders._xml_helpers.XMLCtx.prev (Runtime class dictionary)
- messenger.doc_loaders._xml_helpers.XMLCtx - **DECLARES_METHOD** -> messenger.doc_loaders._xml_helpers.XMLCtx.next (Runtime class dictionary)
- messenger.doc_loaders._xml_helpers.XMLError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- messenger.doc_loaders._xml_helpers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)