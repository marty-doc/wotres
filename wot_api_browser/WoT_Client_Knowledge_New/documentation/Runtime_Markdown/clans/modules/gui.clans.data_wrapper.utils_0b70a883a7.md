# gui.clans.data_wrapper.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.data_wrapper.utils
- **Objects:** 20
- **Updated:** 2026-12-02 11:04:49

## Objects

### gui.clans.data_wrapper.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/data_wrapper/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "FieldsCheckerMixin", 
    "LOG_ERROR", 
    "clans_fmts", 
    "conditionFormatter", 
    "fmtDelegat", 
    "fmtNullValue", 
    "fmtUnavailableValue", 
    "fmtZeroDivisionValue", 
    "formatField", 
    "formatString", 
    "getEfficiency", 
    "getTimestamp", 
    "isValueAvailable", 
    "passCensor", 
    "simpleFormatter", 
    "time_utils", 
    "toPercents"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.FieldsCheckerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCriticalFields", 
    "isFieldValid", 
    "isValid", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.FieldsCheckerMixin._getCriticalFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.FieldsCheckerMixin.isFieldValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.FieldsCheckerMixin.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.FieldsCheckerMixin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.conditionFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.fmtDelegat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.fmtNullValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nullValue=0, dummy=--)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.fmtUnavailableValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fields=(), dummy=--)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.fmtZeroDivisionValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defValue=0, dummy=--)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.formatField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.formatString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.getEfficiency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dividend, delimiter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.getTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (datetimeValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.isValueAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (getter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.simpleFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.data_wrapper.utils.toPercents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.data_wrapper.utils - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin.isFieldValid (Runtime class dictionary)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin.isValid (Runtime class dictionary)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin._getCriticalFields (Runtime class dictionary)
- gui.clans.data_wrapper.utils.FieldsCheckerMixin - **DECLARES_METHOD** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin.update (Runtime class dictionary)
- gui.clans.data_wrapper.utils - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)