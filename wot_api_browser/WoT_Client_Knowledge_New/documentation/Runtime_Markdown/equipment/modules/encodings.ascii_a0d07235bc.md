# encodings.ascii

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/encodings.ascii
- **Objects:** 14
- **Updated:** 2026-12-02 10:58:55

## Objects

### encodings.ascii

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/encodings/ascii.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Codec", 
    "IncrementalDecoder", 
    "IncrementalEncoder", 
    "StreamConverter", 
    "StreamReader", 
    "StreamWriter", 
    "codecs", 
    "getregentry"
  ]
}

### encodings.ascii.Codec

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

### encodings.ascii.Codec.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.ascii.Codec"
}

### encodings.ascii.Codec.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.ascii.Codec"
}

### encodings.ascii.IncrementalDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "decode"
  ], 
  "bases": [
    "codecs.IncrementalDecoder"
  ]
}

### encodings.ascii.IncrementalDecoder.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.ascii.IncrementalDecoder"
}

### encodings.ascii.IncrementalEncoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "encode"
  ], 
  "bases": [
    "codecs.IncrementalEncoder"
  ]
}

### encodings.ascii.IncrementalEncoder.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.ascii.IncrementalEncoder"
}

### encodings.ascii.StreamConverter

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
    "encodings.ascii.StreamWriter", 
    "encodings.ascii.StreamReader"
  ]
}

### encodings.ascii.StreamConverter.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.ascii.StreamConverter"
}

### encodings.ascii.StreamConverter.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.ascii.StreamConverter"
}

### encodings.ascii.StreamReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "encodings.ascii.Codec", 
    "codecs.StreamReader"
  ]
}

### encodings.ascii.StreamWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "encodings.ascii.Codec", 
    "codecs.StreamWriter"
  ]
}

### encodings.ascii.getregentry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- encodings.ascii.StreamWriter - **INHERITS** -> encodings.ascii.Codec (Runtime class __bases__)
- encodings.ascii.StreamWriter - **INHERITS** -> codecs.StreamWriter (Runtime class __bases__)
- encodings.ascii.IncrementalEncoder - **INHERITS** -> codecs.IncrementalEncoder (Runtime class __bases__)
- encodings.ascii.IncrementalEncoder - **DECLARES_METHOD** -> encodings.ascii.IncrementalEncoder.encode (Runtime class dictionary)
- encodings.ascii.StreamConverter - **INHERITS** -> encodings.ascii.StreamWriter (Runtime class __bases__)
- encodings.ascii.StreamConverter - **INHERITS** -> encodings.ascii.StreamReader (Runtime class __bases__)
- encodings.ascii.StreamConverter - **DECLARES_METHOD** -> encodings.ascii.StreamConverter.encode (Runtime class dictionary)
- encodings.ascii.StreamConverter - **DECLARES_METHOD** -> encodings.ascii.StreamConverter.decode (Runtime class dictionary)
- encodings.ascii.Codec - **INHERITS** -> codecs.Codec (Runtime class __bases__)
- encodings.ascii.Codec - **DECLARES_METHOD** -> encodings.ascii.Codec.encode (Runtime class dictionary)
- encodings.ascii.Codec - **DECLARES_METHOD** -> encodings.ascii.Codec.decode (Runtime class dictionary)
- encodings.ascii - **IMPORTS** -> codecs (Runtime module namespace reference)
- encodings.ascii.IncrementalDecoder - **INHERITS** -> codecs.IncrementalDecoder (Runtime class __bases__)
- encodings.ascii.IncrementalDecoder - **DECLARES_METHOD** -> encodings.ascii.IncrementalDecoder.decode (Runtime class dictionary)
- encodings.ascii.StreamReader - **INHERITS** -> encodings.ascii.Codec (Runtime class __bases__)
- encodings.ascii.StreamReader - **INHERITS** -> codecs.StreamReader (Runtime class __bases__)