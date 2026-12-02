# gui.shared.formatters.numbers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.formatters.numbers
- **Objects:** 6
- **Updated:** 2026-12-02 11:16:28

## Objects

### gui.shared.formatters.numbers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/formatters/numbers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Callable", 
    "Optional", 
    "absolute_import", 
    "backport", 
    "formatInt", 
    "makeStringWithThousandSymbol"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.numbers.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model

### gui.shared.formatters.numbers.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.numbers.Callable"
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model

### gui.shared.formatters.numbers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.numbers.formatInt

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.numbers.makeStringWithThousandSymbol

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.formatters.numbers.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- gui.shared.formatters.numbers.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.numbers.Callable - **DECLARES_METHOD** -> gui.shared.formatters.numbers.Callable._gorg (Runtime class dictionary)
- gui.shared.formatters.numbers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)