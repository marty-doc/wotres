# messenger.doc_loaders.colors_schemes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/messenger.doc_loaders.colors_schemes
- **Objects:** 4
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.doc_loaders.colors_schemes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/doc_loaders/colors_schemes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_readColorScheme", 
    "_readColors", 
    "_xml_helpers", 
    "absolute_import", 
    "load"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.colors_schemes._readColorScheme

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, colorScheme)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.colors_schemes._readColors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, colorsNames, defName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.doc_loaders.colors_schemes.load

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, messengerSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- messenger.doc_loaders.colors_schemes - **IMPORTS** -> messenger.doc_loaders._xml_helpers (Runtime module namespace reference)