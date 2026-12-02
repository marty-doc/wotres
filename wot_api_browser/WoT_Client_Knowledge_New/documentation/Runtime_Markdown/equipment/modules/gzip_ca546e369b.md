# gzip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gzip
- **Objects:** 35
- **Updated:** 2026-12-02 11:18:08

## Objects

### gzip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/gzip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FCOMMENT", 
    "FEXTRA", 
    "FHCRC", 
    "FNAME", 
    "FTEXT", 
    "GzipFile", 
    "READ", 
    "WRITE", 
    "_test", 
    "io", 
    "open", 
    "os", 
    "read32", 
    "struct", 
    "sys", 
    "time", 
    "write32u", 
    "zlib"
  ]
}

### gzip.FCOMMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gzip.FEXTRA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gzip.FHCRC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gzip.FNAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gzip.FTEXT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Localization and Text

### gzip.GzipFile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_add_read_data", 
    "_check_closed", 
    "_init_read", 
    "_init_write", 
    "_read", 
    "_read_eof", 
    "_read_gzip_header", 
    "_unread", 
    "_write_gzip_header", 
    "close", 
    "closed", 
    "filename", 
    "fileno", 
    "flush", 
    "max_read_chunk", 
    "myfileobj", 
    "read", 
    "readable", 
    "readline", 
    "rewind", 
    "seek", 
    "seekable", 
    "writable", 
    "write"
  ], 
  "bases": [
    "io.BufferedIOBase"
  ]
}

### gzip.GzipFile._add_read_data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile._check_closed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile._init_read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile._init_write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile._read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile._read_eof

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile._read_gzip_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile._unread

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buf)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile._write_gzip_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.closed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.filename

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.fileno

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.flush

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.readable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.readline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.rewind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.seek

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.seekable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.writable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.GzipFile.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gzip.GzipFile"
}

### gzip.READ

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gzip.WRITE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gzip._test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gzip.open

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gzip.read32

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (input)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gzip.write32u

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (output, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gzip - **IMPORTS** -> io (Runtime module namespace reference)
- gzip - **IMPORTS** -> sys (Runtime module namespace reference)
- gzip - **IMPORTS** -> struct (Runtime module namespace reference)
- gzip - **IMPORTS** -> zlib (Runtime module namespace reference)
- gzip.GzipFile - **INHERITS** -> io.BufferedIOBase (Runtime class __bases__)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.read (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._write_gzip_header (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._check_closed (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._read_eof (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.writable (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.flush (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.seekable (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.close (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._init_read (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._read_gzip_header (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.seek (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.readline (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.fileno (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._read (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.readable (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._init_write (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_PROPERTY** -> gzip.GzipFile.filename (Runtime property descriptor)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.write (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._unread (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_PROPERTY** -> gzip.GzipFile.closed (Runtime property descriptor)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile.rewind (Runtime class dictionary)
- gzip.GzipFile - **DECLARES_METHOD** -> gzip.GzipFile._add_read_data (Runtime class dictionary)
- gzip - **IMPORTS** -> time (Runtime module namespace reference)
- gzip - **IMPORTS** -> os (Runtime module namespace reference)