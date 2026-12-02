# helpers.html

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.html
- **Objects:** 5
- **Updated:** 2026-12-02 11:18:16

## Objects

### helpers.html

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/html/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "_getText_re", 
    "_search", 
    "absolute_import", 
    "escape", 
    "i18n", 
    "re", 
    "templates", 
    "translation"
  ]
}

### helpers.html.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.html._search

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (match)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.html.escape

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.html.translation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

## Relationships

- helpers.html - **IMPORTS** -> helpers.html.templates (Runtime module namespace reference)
- helpers.html - **IMPORTS** -> re (Runtime module namespace reference)
- helpers.html - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)