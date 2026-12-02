# gui.shared.tooltips.complex_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.tooltips.complex_formatters
- **Objects:** 10
- **Updated:** 2026-12-02 11:17:13

## Objects

### gui.shared.tooltips.complex_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/complex_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BLOCK_TAGS_MAP", 
    "_TEXT_FORMAT", 
    "_TOOLTIP_KIND", 
    "_doFormatToolTipFromKey", 
    "_doFormatToolTipFromText", 
    "_getFormattedText", 
    "_getTags", 
    "absolute_import", 
    "doFormatData", 
    "doFormatToolTip", 
    "i18n", 
    "makeHtmlString", 
    "stripColorTagDescrTags"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.complex_formatters._TEXT_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0[0]}{1}{0[1]}
<font size='1' > </font>


**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.complex_formatters._doFormatToolTipFromKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipID, formatType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.complex_formatters._doFormatToolTipFromText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipID, formatType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.complex_formatters._getFormattedText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, blockType, formatType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.complex_formatters._getTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (blockType, formatType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.complex_formatters.doFormatData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data, formatType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.complex_formatters.doFormatToolTip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipID, formatType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.complex_formatters.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.complex_formatters.stripColorTagDescrTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.tooltips.complex_formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)