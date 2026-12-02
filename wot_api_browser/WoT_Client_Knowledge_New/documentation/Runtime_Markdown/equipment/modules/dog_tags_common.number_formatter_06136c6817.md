# dog_tags_common.number_formatter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dog_tags_common.number_formatter
- **Objects:** 13
- **Updated:** 2026-12-02 10:58:52

## Objects

### dog_tags_common.number_formatter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dog_tags_common/number_formatter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ComponentNumberType", 
    "_TRAILING_ZEROES_RE", 
    "_formatMillions", 
    "_formatThousands", 
    "_millionDivider", 
    "_replacements", 
    "absolute_import", 
    "customRound", 
    "defaultdict", 
    "division", 
    "floor", 
    "formatComponentValue", 
    "formatNumber", 
    "formatPercentage", 
    "language", 
    "re", 
    "typing"
  ]
}

### dog_tags_common.number_formatter.ComponentNumberType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NUMBER", 
    "PERCENTAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.number_formatter.ComponentNumberType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.number_formatter.ComponentNumberType"
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.number_formatter._formatMillions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (locale, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dog_tags_common.number_formatter._formatThousands

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dog_tags_common.number_formatter.customRound

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dog_tags_common.number_formatter.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### dog_tags_common.number_formatter.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dog_tags_common.number_formatter.defaultdict"
}

### dog_tags_common.number_formatter.floor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dog_tags_common.number_formatter.formatComponentValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### dog_tags_common.number_formatter.formatNumber

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dog_tags_common.number_formatter.formatPercentage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dog_tags_common.number_formatter.language

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ko

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Localization and Text

## Relationships

- dog_tags_common.number_formatter.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dog_tags_common.number_formatter.defaultdict - **DECLARES_METHOD** -> dog_tags_common.number_formatter.defaultdict.copy (Runtime class dictionary)
- dog_tags_common.number_formatter - **IMPORTS** -> re (Runtime module namespace reference)
- dog_tags_common.number_formatter - **IMPORTS** -> typing (Runtime module namespace reference)
- dog_tags_common.number_formatter.ComponentNumberType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- dog_tags_common.number_formatter.ComponentNumberType - **DECLARES_METHOD** -> dog_tags_common.number_formatter.ComponentNumberType._member_type_ (Runtime class dictionary)