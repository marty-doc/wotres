# future.moves.urllib.error

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.moves.urllib.error
- **Objects:** 9
- **Updated:** 2026-12-02 11:00:00

## Objects

### future.moves.urllib.error

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/moves/urllib/error.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ContentTooShortError", 
    "HTTPError", 
    "PY3", 
    "URLError", 
    "absolute_import", 
    "suspend_hooks"
  ]
}

### future.moves.urllib.error.ContentTooShortError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### future.moves.urllib.error.HTTPError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HTTPError__super_init", 
    "info", 
    "reason"
  ], 
  "bases": [
    "urllib2.URLError", 
    "urllib.addinfourl"
  ]
}

### future.moves.urllib.error.HTTPError._HTTPError__super_init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.error.HTTPError"
}

### future.moves.urllib.error.HTTPError.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.error.HTTPError"
}

### future.moves.urllib.error.HTTPError.reason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.moves.urllib.error.HTTPError"
}

### future.moves.urllib.error.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### future.moves.urllib.error.URLError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### future.moves.urllib.error.suspend_hooks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- future.moves.urllib.error.HTTPError - **INHERITS** -> urllib2.URLError (Runtime class __bases__)
- future.moves.urllib.error.HTTPError - **INHERITS** -> urllib.addinfourl (Runtime class __bases__)
- future.moves.urllib.error.HTTPError - **DECLARES_METHOD** -> future.moves.urllib.error.HTTPError.info (Runtime class dictionary)
- future.moves.urllib.error.HTTPError - **DECLARES_PROPERTY** -> future.moves.urllib.error.HTTPError.reason (Runtime property descriptor)
- future.moves.urllib.error.HTTPError - **DECLARES_METHOD** -> future.moves.urllib.error.HTTPError._HTTPError__super_init (Runtime class dictionary)
- future.moves.urllib.error.suspend_hooks - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.moves.urllib.error.ContentTooShortError - **INHERITS** -> exceptions.IOError (Runtime class __bases__)
- future.moves.urllib.error.URLError - **INHERITS** -> exceptions.IOError (Runtime class __bases__)