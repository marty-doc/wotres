# gui.wgnc.xml.format_by_tags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.xml.format_by_tags
- **Objects:** 40
- **Updated:** 2026-12-02 11:18:06

## Objects

### gui.wgnc.xml.format_by_tags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/xml/format_by_tags.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_WARNING", 
    "_DateTimeFormatter", 
    "_FloatFormatter", 
    "_GoldFormatter", 
    "_IntegerFormatter", 
    "_LINK_HTML", 
    "_LinkFormatter", 
    "_LocalizationFormatter", 
    "_LongDateFormatter", 
    "_LongTimeFormatter", 
    "_NiceNumberFormatter", 
    "_RE_FLAGS", 
    "_ShortDateFormatter", 
    "_ShortTimeFormatter", 
    "_TagFormatter", 
    "_TimeFormatter", 
    "_ValueFormatter", 
    "_formatters", 
    "backport", 
    "formatText", 
    "i18n", 
    "re"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, XML and Game Configuration

### gui.wgnc.xml.format_by_tags.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._DateTimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._DateTimeFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._DateTimeFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._FloatFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._FloatFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._FloatFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._GoldFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._GoldFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._GoldFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._IntegerFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._IntegerFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._IntegerFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LINK_HTML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<a href="event:{0}">{1}</a>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LinkFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_makePattern", 
    "_prepare"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TagFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LinkFormatter._makePattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._LinkFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LinkFormatter._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._LinkFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LocalizationFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_makePattern", 
    "_prepare"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TagFormatter"
  ]
}

**Additional Topics:** User Interface, Localization and Text, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LocalizationFormatter._makePattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._LocalizationFormatter"
}

**Additional Topics:** User Interface, Localization and Text, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LocalizationFormatter._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._LocalizationFormatter"
}

**Additional Topics:** User Interface, Localization and Text, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LongDateFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LongDateFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._LongDateFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LongTimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._LongTimeFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._LongTimeFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._NiceNumberFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._NiceNumberFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._NiceNumberFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._RE_FLAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

40

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._ShortDateFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._ShortDateFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._ShortDateFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._ShortTimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TimeFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._ShortTimeFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._ShortTimeFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._TagFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_compiled", 
    "_makePattern", 
    "_prepare", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._TagFormatter._makePattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._TagFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._TagFormatter._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._TagFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._TagFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._TagFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLocalTime"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._ValueFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._TimeFormatter._getLocalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._TimeFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._ValueFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getValue", 
    "_makePattern", 
    "_prepare"
  ], 
  "bases": [
    "gui.wgnc.xml.format_by_tags._TagFormatter"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._ValueFormatter._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._ValueFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._ValueFormatter._makePattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._ValueFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags._ValueFormatter._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.format_by_tags._ValueFormatter"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.format_by_tags.formatText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, XML and Game Configuration

## Relationships

- gui.wgnc.xml.format_by_tags._ValueFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._TagFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._ValueFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._ValueFormatter._makePattern (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._ValueFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._ValueFormatter._prepare (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._ValueFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._ValueFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._TagFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._TagFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._TagFormatter._makePattern (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._TagFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._TagFormatter._prepare (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._TagFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._TagFormatter.format (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LocalizationFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._TagFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._LocalizationFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._LocalizationFormatter._makePattern (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LocalizationFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._LocalizationFormatter._prepare (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._ShortDateFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._ShortDateFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._ShortDateFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LongDateFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._LongDateFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._LongDateFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.wgnc.xml.format_by_tags - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.wgnc.xml.format_by_tags._TimeFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._TimeFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._TimeFormatter._getLocalTime (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._FloatFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._FloatFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._FloatFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._GoldFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._GoldFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._GoldFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags - **IMPORTS** -> re (Runtime module namespace reference)
- gui.wgnc.xml.format_by_tags._ShortTimeFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._ShortTimeFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._ShortTimeFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._DateTimeFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._DateTimeFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._DateTimeFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._NiceNumberFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._NiceNumberFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._NiceNumberFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LongTimeFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._TimeFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._LongTimeFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._LongTimeFormatter._getValue (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LinkFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._TagFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._LinkFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._LinkFormatter._makePattern (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._LinkFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._LinkFormatter._prepare (Runtime class dictionary)
- gui.wgnc.xml.format_by_tags._IntegerFormatter - **INHERITS** -> gui.wgnc.xml.format_by_tags._ValueFormatter (Runtime class __bases__)
- gui.wgnc.xml.format_by_tags._IntegerFormatter - **DECLARES_METHOD** -> gui.wgnc.xml.format_by_tags._IntegerFormatter._getValue (Runtime class dictionary)