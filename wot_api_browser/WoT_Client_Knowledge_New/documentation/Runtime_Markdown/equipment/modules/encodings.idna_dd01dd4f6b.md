# encodings.idna

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/encodings.idna
- **Objects:** 15
- **Updated:** 2026-12-02 10:58:55

## Objects

### encodings.idna

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/encodings/idna.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Codec", 
    "IncrementalDecoder", 
    "IncrementalEncoder", 
    "StreamReader", 
    "StreamWriter", 
    "ToASCII", 
    "ToUnicode", 
    "ace_prefix", 
    "codecs", 
    "dots", 
    "getregentry", 
    "nameprep", 
    "re", 
    "stringprep", 
    "uace_prefix", 
    "unicodedata"
  ]
}

### encodings.idna.Codec

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "decode", 
    "encode"
  ], 
  "bases": [
    "codecs.Codec"
  ]
}

### encodings.idna.Codec.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.idna.Codec"
}

### encodings.idna.Codec.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.idna.Codec"
}

### encodings.idna.IncrementalDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buffer_decode"
  ], 
  "bases": [
    "codecs.BufferedIncrementalDecoder"
  ]
}

### encodings.idna.IncrementalDecoder._buffer_decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, input, errors, final)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.idna.IncrementalDecoder"
}

### encodings.idna.IncrementalEncoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buffer_encode"
  ], 
  "bases": [
    "codecs.BufferedIncrementalEncoder"
  ]
}

### encodings.idna.IncrementalEncoder._buffer_encode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, input, errors, final)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.idna.IncrementalEncoder"
}

### encodings.idna.StreamReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "encodings.idna.Codec", 
    "codecs.StreamReader"
  ]
}

### encodings.idna.StreamWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "encodings.idna.Codec", 
    "codecs.StreamWriter"
  ]
}

### encodings.idna.ToASCII

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### encodings.idna.ToUnicode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### encodings.idna.ace_prefix

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xn--

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### encodings.idna.getregentry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### encodings.idna.nameprep

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- encodings.idna.StreamWriter - **INHERITS** -> encodings.idna.Codec (Runtime class __bases__)
- encodings.idna.StreamWriter - **INHERITS** -> codecs.StreamWriter (Runtime class __bases__)
- encodings.idna.IncrementalDecoder - **INHERITS** -> codecs.BufferedIncrementalDecoder (Runtime class __bases__)
- encodings.idna.IncrementalDecoder - **DECLARES_METHOD** -> encodings.idna.IncrementalDecoder._buffer_decode (Runtime class dictionary)
- encodings.idna.Codec - **INHERITS** -> codecs.Codec (Runtime class __bases__)
- encodings.idna.Codec - **DECLARES_METHOD** -> encodings.idna.Codec.encode (Runtime class dictionary)
- encodings.idna.Codec - **DECLARES_METHOD** -> encodings.idna.Codec.decode (Runtime class dictionary)
- encodings.idna.IncrementalEncoder - **INHERITS** -> codecs.BufferedIncrementalEncoder (Runtime class __bases__)
- encodings.idna.IncrementalEncoder - **DECLARES_METHOD** -> encodings.idna.IncrementalEncoder._buffer_encode (Runtime class dictionary)
- encodings.idna - **IMPORTS** -> stringprep (Runtime module namespace reference)
- encodings.idna - **IMPORTS** -> re (Runtime module namespace reference)
- encodings.idna.StreamReader - **INHERITS** -> encodings.idna.Codec (Runtime class __bases__)
- encodings.idna.StreamReader - **INHERITS** -> codecs.StreamReader (Runtime class __bases__)
- encodings.idna - **IMPORTS** -> codecs (Runtime module namespace reference)