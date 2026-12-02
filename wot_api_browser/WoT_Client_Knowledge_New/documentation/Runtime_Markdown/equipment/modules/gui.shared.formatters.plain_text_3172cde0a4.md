# gui.shared.formatters.plain_text

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.formatters.plain_text
- **Objects:** 5
- **Updated:** 2026-12-02 11:16:28

## Objects

### gui.shared.formatters.plain_text

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/formatters/plain_text.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FORMATTER_IDS", 
    "PlainTextFormatter", 
    "absolute_import", 
    "formatters", 
    "getDefaultPlainTextFormatters", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.plain_text.FORMATTER_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX", 
    "COMPLEX_RELATION", 
    "CUMULATIVE", 
    "DESCRIPTION", 
    "RELATION", 
    "SIMPLE_TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.plain_text.PlainTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatters", 
    "getPlainTextFromFormattedField"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.plain_text.PlainTextFormatter.getPlainTextFromFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, formattableField)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.plain_text.PlainTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.plain_text.getDefaultPlainTextFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.shared.formatters.plain_text.FORMATTER_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.plain_text - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.formatters.plain_text.PlainTextFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.plain_text.PlainTextFormatter - **DECLARES_METHOD** -> gui.shared.formatters.plain_text.PlainTextFormatter.getPlainTextFromFormattedField (Runtime class dictionary)
- gui.shared.formatters.plain_text - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)