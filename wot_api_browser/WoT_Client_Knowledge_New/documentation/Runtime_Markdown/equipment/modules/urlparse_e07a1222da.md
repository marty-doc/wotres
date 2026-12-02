# urlparse

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/urlparse
- **Objects:** 28
- **Updated:** 2026-12-02 11:23:17

## Objects

### urlparse

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/urlparse.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "MAX_CACHE_SIZE", 
    "ParseResult", 
    "ResultMixin", 
    "SplitResult", 
    "_asciire", 
    "_checknetloc", 
    "_hexdig", 
    "_hextochr", 
    "_is_unicode", 
    "_parse_cache", 
    "_splitnetloc", 
    "_splitparams", 
    "clear_cache", 
    "namedtuple", 
    "non_hierarchical", 
    "parse_qs", 
    "parse_qsl", 
    "re", 
    "scheme_chars", 
    "unquote", 
    "urldefrag", 
    "urljoin", 
    "urlparse", 
    "urlsplit", 
    "urlunparse", 
    "urlunsplit", 
    "uses_fragment", 
    "uses_netloc", 
    "uses_params", 
    "uses_query", 
    "uses_relative"
  ]
}

### urlparse.MAX_CACHE_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### urlparse.ParseResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "geturl"
  ], 
  "bases": [
    "urlparse.ParseResult", 
    "urlparse.ResultMixin"
  ]
}

### urlparse.ParseResult.geturl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urlparse.ParseResult"
}

### urlparse.ResultMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "hostname", 
    "password", 
    "port", 
    "username"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### urlparse.ResultMixin.hostname

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urlparse.ResultMixin"
}

### urlparse.ResultMixin.password

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urlparse.ResultMixin"
}

### urlparse.ResultMixin.port

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urlparse.ResultMixin"
}

### urlparse.ResultMixin.username

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urlparse.ResultMixin"
}

### urlparse.SplitResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "geturl"
  ], 
  "bases": [
    "urlparse.SplitResult", 
    "urlparse.ResultMixin"
  ]
}

### urlparse.SplitResult.geturl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "urlparse.SplitResult"
}

### urlparse._checknetloc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (netloc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse._hexdig

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0123456789ABCDEFabcdef

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### urlparse._is_unicode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### urlparse._splitnetloc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse._splitparams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.clear_cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.namedtuple

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.parse_qs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.parse_qsl

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.scheme_chars

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+-.

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### urlparse.unquote

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.urldefrag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.urljoin

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.urlparse

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.urlsplit

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.urlunparse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### urlparse.urlunsplit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- urlparse.ParseResult - **INHERITS** -> urlparse.ParseResult (Runtime class __bases__)
- urlparse.ParseResult - **INHERITS** -> urlparse.ResultMixin (Runtime class __bases__)
- urlparse.ParseResult - **DECLARES_METHOD** -> urlparse.ParseResult.geturl (Runtime class dictionary)
- urlparse.ResultMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- urlparse.ResultMixin - **DECLARES_PROPERTY** -> urlparse.ResultMixin.username (Runtime property descriptor)
- urlparse.ResultMixin - **DECLARES_PROPERTY** -> urlparse.ResultMixin.hostname (Runtime property descriptor)
- urlparse.ResultMixin - **DECLARES_PROPERTY** -> urlparse.ResultMixin.password (Runtime property descriptor)
- urlparse.ResultMixin - **DECLARES_PROPERTY** -> urlparse.ResultMixin.port (Runtime property descriptor)
- urlparse.SplitResult - **INHERITS** -> urlparse.SplitResult (Runtime class __bases__)
- urlparse.SplitResult - **INHERITS** -> urlparse.ResultMixin (Runtime class __bases__)
- urlparse.SplitResult - **DECLARES_METHOD** -> urlparse.SplitResult.geturl (Runtime class dictionary)
- urlparse - **IMPORTS** -> re (Runtime module namespace reference)