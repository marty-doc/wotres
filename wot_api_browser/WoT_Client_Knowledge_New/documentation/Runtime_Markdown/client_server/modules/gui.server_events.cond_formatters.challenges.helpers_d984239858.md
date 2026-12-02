# gui.server_events.cond_formatters.challenges.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.cond_formatters.challenges.helpers
- **Objects:** 15
- **Updated:** 2026-12-02 11:16:07

## Objects

### gui.server_events.cond_formatters.challenges.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/cond_formatters/challenges/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_CONDITION_TEXT_RES", 
    "DEFAULT_CONDITION_TITLE_TEXT_RES", 
    "FORMATTER_IDS", 
    "FormattableField", 
    "_createText", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getRelationValue", 
    "logging", 
    "packDescriptionField", 
    "packTitleField"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.DEFAULT_CONDITION_TEXT_RES

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.DEFAULT_CONDITION_TITLE_TEXT_RES

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.FORMATTER_IDS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.FormattableField

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FormattableField(formatterID, args)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "formatterID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.FormattableField._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.FormattableField._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FormattableField object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.FormattableField._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FormattableField object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.FormattableField.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.FormattableField.formatterID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.challenges.helpers.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers._createText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (textRes, defaultRes, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.cond_formatters.challenges.helpers._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.cond_formatters.challenges.helpers.getRelationValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (condition)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.packDescriptionField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (textRes, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.challenges.helpers.packTitleField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (textRes, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.cond_formatters.challenges.helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.server_events.cond_formatters.challenges.helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.cond_formatters.challenges.helpers.FORMATTER_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.challenges.helpers.FormattableField._make (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.challenges.helpers.FormattableField.args (Runtime property descriptor)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.challenges.helpers.FormattableField._replace (Runtime class dictionary)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.challenges.helpers.FormattableField.formatterID (Runtime property descriptor)
- gui.server_events.cond_formatters.challenges.helpers.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.challenges.helpers.FormattableField._asdict (Runtime class dictionary)