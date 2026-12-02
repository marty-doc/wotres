# json.decoder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/json.decoder
- **Objects:** 19
- **Updated:** 2026-12-02 11:20:22

## Objects

### json.decoder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/json/decoder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BACKSLASH", 
    "DEFAULT_ENCODING", 
    "FLAGS", 
    "JSONArray", 
    "JSONDecoder", 
    "JSONObject", 
    "NaN", 
    "NegInf", 
    "PosInf", 
    "STRINGCHUNK", 
    "WHITESPACE", 
    "WHITESPACE_STR", 
    "_CONSTANTS", 
    "_decode_uXXXX", 
    "_floatconstants", 
    "c_scanstring", 
    "errmsg", 
    "linecol", 
    "py_scanstring", 
    "re", 
    "scanner", 
    "scanstring", 
    "struct", 
    "sys"
  ]
}

### json.decoder.DEFAULT_ENCODING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

utf-8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### json.decoder.FLAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

88

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### json.decoder.JSONArray

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.decoder.JSONDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "decode", 
    "raw_decode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.decoder.JSONDecoder.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "json.decoder.JSONDecoder"
}

### json.decoder.JSONDecoder.raw_decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "json.decoder.JSONDecoder"
}

### json.decoder.JSONObject

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.decoder.NaN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nan

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### json.decoder.NegInf

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-inf

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### json.decoder.PosInf

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

inf

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### json.decoder.WHITESPACE_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

 	


**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### json.decoder._decode_uXXXX

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s, pos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.decoder._floatconstants

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.decoder.c_scanstring

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

scanstring(basestring, end, encoding, strict=True) -> (str, end)

Scan the string s for a JSON string. End is the index of the
character in s after the quote that started the JSON string.
Unescapes all valid JSON string escape sequences and raises ValueError
on attempt to decode an invalid string. If strict is False then literal
control characters are allowed in the string.

Returns a tuple of the decoded string and the index of the character in s
after the end quote.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.decoder.errmsg

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.decoder.linecol

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (doc, pos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.decoder.py_scanstring

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.decoder.scanstring

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

scanstring(basestring, end, encoding, strict=True) -> (str, end)

Scan the string s for a JSON string. End is the index of the
character in s after the quote that started the JSON string.
Unescapes all valid JSON string escape sequences and raises ValueError
on attempt to decode an invalid string. If strict is False then literal
control characters are allowed in the string.

Returns a tuple of the decoded string and the index of the character in s
after the end quote.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- json.decoder - **IMPORTS** -> json.scanner (Runtime module namespace reference)
- json.decoder.JSONDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- json.decoder.JSONDecoder - **DECLARES_METHOD** -> json.decoder.JSONDecoder.decode (Runtime class dictionary)
- json.decoder.JSONDecoder - **DECLARES_METHOD** -> json.decoder.JSONDecoder.raw_decode (Runtime class dictionary)
- json.decoder - **IMPORTS** -> sys (Runtime module namespace reference)
- json.decoder - **IMPORTS** -> re (Runtime module namespace reference)
- json.decoder - **IMPORTS** -> struct (Runtime module namespace reference)