# encodings.latin_1

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/encodings.latin_1
- **Objects:** 14
- **Updated:** 2026-12-02 10:58:55

## Objects

### encodings.latin_1

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/encodings/latin_1.pyc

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

### encodings.latin_1.Codec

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

### encodings.latin_1.Codec.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.latin_1.Codec"
}

### encodings.latin_1.Codec.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.latin_1.Codec"
}

### encodings.latin_1.IncrementalDecoder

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

### encodings.latin_1.IncrementalDecoder.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.latin_1.IncrementalDecoder"
}

### encodings.latin_1.IncrementalEncoder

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

### encodings.latin_1.IncrementalEncoder.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.latin_1.IncrementalEncoder"
}

### encodings.latin_1.StreamConverter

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
    "encodings.latin_1.StreamWriter", 
    "encodings.latin_1.StreamReader"
  ]
}

### encodings.latin_1.StreamConverter.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.latin_1.StreamConverter"
}

### encodings.latin_1.StreamConverter.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "encodings.latin_1.StreamConverter"
}

### encodings.latin_1.StreamReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "encodings.latin_1.Codec", 
    "codecs.StreamReader"
  ]
}

### encodings.latin_1.StreamWriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "encodings.latin_1.Codec", 
    "codecs.StreamWriter"
  ]
}

### encodings.latin_1.getregentry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- encodings.latin_1.StreamWriter - **INHERITS** -> encodings.latin_1.Codec (Runtime class __bases__)
- encodings.latin_1.StreamWriter - **INHERITS** -> codecs.StreamWriter (Runtime class __bases__)
- encodings.latin_1.IncrementalEncoder - **INHERITS** -> codecs.IncrementalEncoder (Runtime class __bases__)
- encodings.latin_1.IncrementalEncoder - **DECLARES_METHOD** -> encodings.latin_1.IncrementalEncoder.encode (Runtime class dictionary)
- encodings.latin_1.StreamConverter - **INHERITS** -> encodings.latin_1.StreamWriter (Runtime class __bases__)
- encodings.latin_1.StreamConverter - **INHERITS** -> encodings.latin_1.StreamReader (Runtime class __bases__)
- encodings.latin_1.StreamConverter - **DECLARES_METHOD** -> encodings.latin_1.StreamConverter.encode (Runtime class dictionary)
- encodings.latin_1.StreamConverter - **DECLARES_METHOD** -> encodings.latin_1.StreamConverter.decode (Runtime class dictionary)
- encodings.latin_1.Codec - **INHERITS** -> codecs.Codec (Runtime class __bases__)
- encodings.latin_1.Codec - **DECLARES_METHOD** -> encodings.latin_1.Codec.encode (Runtime class dictionary)
- encodings.latin_1.Codec - **DECLARES_METHOD** -> encodings.latin_1.Codec.decode (Runtime class dictionary)
- encodings.latin_1 - **IMPORTS** -> codecs (Runtime module namespace reference)
- encodings.latin_1.IncrementalDecoder - **INHERITS** -> codecs.IncrementalDecoder (Runtime class __bases__)
- encodings.latin_1.IncrementalDecoder - **DECLARES_METHOD** -> encodings.latin_1.IncrementalDecoder.decode (Runtime class dictionary)
- encodings.latin_1.StreamReader - **INHERITS** -> encodings.latin_1.Codec (Runtime class __bases__)
- encodings.latin_1.StreamReader - **INHERITS** -> codecs.StreamReader (Runtime class __bases__)