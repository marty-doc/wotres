# encodings.utf_16

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/encodings.utf_16
- **Objects:** 18
- **Updated:** 2026-12-02 10:58:55

## Objects

### encodings.utf_16

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/encodings/utf_16.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IncrementalDecoder", 
    "IncrementalEncoder", 
    "StreamReader", 
    "StreamWriter", 
    "codecs", 
    "decode", 
    "encode", 
    "getregentry", 
    "sys"
  ]
}

### encodings.utf_16.IncrementalDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buffer_decode", 
    "reset"
  ], 
  "bases": [
    "codecs.BufferedIncrementalDecoder"
  ]
}

### encodings.utf_16.IncrementalDecoder._buffer_decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, input, errors, final)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.IncrementalDecoder"
}

### encodings.utf_16.IncrementalDecoder.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.IncrementalDecoder"
}

### encodings.utf_16.IncrementalEncoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "encode", 
    "getstate", 
    "reset", 
    "setstate"
  ], 
  "bases": [
    "codecs.IncrementalEncoder"
  ]
}

### encodings.utf_16.IncrementalEncoder.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.IncrementalEncoder"
}

### encodings.utf_16.IncrementalEncoder.getstate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.IncrementalEncoder"
}

### encodings.utf_16.IncrementalEncoder.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.IncrementalEncoder"
}

### encodings.utf_16.IncrementalEncoder.setstate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.IncrementalEncoder"
}

### encodings.utf_16.StreamReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "decode", 
    "reset"
  ], 
  "bases": [
    "codecs.StreamReader"
  ]
}

### encodings.utf_16.StreamReader.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.StreamReader"
}

### encodings.utf_16.StreamReader.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.StreamReader"
}

### encodings.utf_16.StreamWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "encode", 
    "reset"
  ], 
  "bases": [
    "codecs.StreamWriter"
  ]
}

### encodings.utf_16.StreamWriter.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.StreamWriter"
}

### encodings.utf_16.StreamWriter.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.utf_16.StreamWriter"
}

### encodings.utf_16.decode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### encodings.utf_16.encode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### encodings.utf_16.getregentry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- encodings.utf_16.IncrementalEncoder - **INHERITS** -> codecs.IncrementalEncoder (Runtime class __bases__)
- encodings.utf_16.IncrementalEncoder - **DECLARES_METHOD** -> encodings.utf_16.IncrementalEncoder.reset (Runtime class dictionary)
- encodings.utf_16.IncrementalEncoder - **DECLARES_METHOD** -> encodings.utf_16.IncrementalEncoder.getstate (Runtime class dictionary)
- encodings.utf_16.IncrementalEncoder - **DECLARES_METHOD** -> encodings.utf_16.IncrementalEncoder.encode (Runtime class dictionary)
- encodings.utf_16.IncrementalEncoder - **DECLARES_METHOD** -> encodings.utf_16.IncrementalEncoder.setstate (Runtime class dictionary)
- encodings.utf_16.StreamWriter - **INHERITS** -> codecs.StreamWriter (Runtime class __bases__)
- encodings.utf_16.StreamWriter - **DECLARES_METHOD** -> encodings.utf_16.StreamWriter.reset (Runtime class dictionary)
- encodings.utf_16.StreamWriter - **DECLARES_METHOD** -> encodings.utf_16.StreamWriter.encode (Runtime class dictionary)
- encodings.utf_16 - **IMPORTS** -> sys (Runtime module namespace reference)
- encodings.utf_16 - **IMPORTS** -> codecs (Runtime module namespace reference)
- encodings.utf_16.IncrementalDecoder - **INHERITS** -> codecs.BufferedIncrementalDecoder (Runtime class __bases__)
- encodings.utf_16.IncrementalDecoder - **DECLARES_METHOD** -> encodings.utf_16.IncrementalDecoder.reset (Runtime class dictionary)
- encodings.utf_16.IncrementalDecoder - **DECLARES_METHOD** -> encodings.utf_16.IncrementalDecoder._buffer_decode (Runtime class dictionary)
- encodings.utf_16.StreamReader - **INHERITS** -> codecs.StreamReader (Runtime class __bases__)
- encodings.utf_16.StreamReader - **DECLARES_METHOD** -> encodings.utf_16.StreamReader.reset (Runtime class dictionary)
- encodings.utf_16.StreamReader - **DECLARES_METHOD** -> encodings.utf_16.StreamReader.decode (Runtime class dictionary)