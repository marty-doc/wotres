# mimetools

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/mimetools
- **Objects:** 25
- **Updated:** 2026-12-02 11:22:04

## Objects

### mimetools

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/mimetools.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "Message", 
    "_counter", 
    "_counter_lock", 
    "_get_next_counter", 
    "_prefix", 
    "catch_warnings", 
    "choose_boundary", 
    "copybinary", 
    "copyliteral", 
    "decode", 
    "decodetab", 
    "encode", 
    "encodetab", 
    "filterwarnings", 
    "os", 
    "pipethrough", 
    "pipeto", 
    "rfc822", 
    "sys", 
    "tempfile", 
    "uudecode_pipe", 
    "warnpy3k"
  ]
}

### mimetools.Message

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getencoding", 
    "getmaintype", 
    "getparam", 
    "getparamnames", 
    "getplist", 
    "getsubtype", 
    "gettype", 
    "parseplist", 
    "parsetype"
  ], 
  "bases": [
    "rfc822.Message"
  ]
}

### mimetools.Message.getencoding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getmaintype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getparam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getparamnames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getplist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getsubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.gettype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.parseplist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.parsetype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetools.Message"
}

### mimetools._counter

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Statistics and Analytics

### mimetools._get_next_counter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### mimetools._prefix

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### mimetools.catch_warnings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### mimetools.choose_boundary

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetools.copybinary

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (input, output)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetools.copyliteral

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (input, output)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetools.decode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (input, output, encoding)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetools.encode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (input, output, encoding)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetools.filterwarnings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### mimetools.pipethrough

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (input, command, output)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetools.pipeto

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (input, command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetools.uudecode_pipe

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

(
TEMP=/tmp/@uu.$$
sed "s%^begin [0-7][0-7]* .*%begin 600 $TEMP%" | uudecode
cat $TEMP
rm $TEMP
)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### mimetools.warnpy3k

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- mimetools - **IMPORTS** -> rfc822 (Runtime module namespace reference)
- mimetools.catch_warnings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- mimetools - **IMPORTS** -> sys (Runtime module namespace reference)
- mimetools - **IMPORTS** -> tempfile (Runtime module namespace reference)
- mimetools.Message - **INHERITS** -> rfc822.Message (Runtime class __bases__)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.getparamnames (Runtime class dictionary)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.getmaintype (Runtime class dictionary)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.parsetype (Runtime class dictionary)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.getparam (Runtime class dictionary)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.getencoding (Runtime class dictionary)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.parseplist (Runtime class dictionary)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.getsubtype (Runtime class dictionary)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.gettype (Runtime class dictionary)
- mimetools.Message - **DECLARES_METHOD** -> mimetools.Message.getplist (Runtime class dictionary)
- mimetools - **IMPORTS** -> os (Runtime module namespace reference)