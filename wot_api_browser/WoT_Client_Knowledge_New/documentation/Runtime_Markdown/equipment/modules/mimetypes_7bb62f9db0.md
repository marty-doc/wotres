# mimetypes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/mimetypes
- **Objects:** 17
- **Updated:** 2026-12-02 11:22:04

## Objects

### mimetypes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/mimetypes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "MimeTypes", 
    "_db", 
    "_default_mime_types", 
    "_winreg", 
    "add_type", 
    "common_types", 
    "encodings_map", 
    "guess_all_extensions", 
    "guess_extension", 
    "guess_type", 
    "init", 
    "inited", 
    "knownfiles", 
    "os", 
    "posixpath", 
    "read_mime_types", 
    "suffix_map", 
    "sys", 
    "types_map", 
    "urllib"
  ]
}

### mimetypes.MimeTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "add_type", 
    "guess_all_extensions", 
    "guess_extension", 
    "guess_type", 
    "read", 
    "read_windows_registry", 
    "readfp"
  ], 
  "bases": []
}

### mimetypes.MimeTypes.add_type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.guess_all_extensions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.guess_extension

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.guess_type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes.MimeTypes.read_windows_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetypes.MimeTypes"
}

**Additional Topics:** Platform and System Integration, User Interface

### mimetypes.MimeTypes.readfp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "mimetypes.MimeTypes"
}

### mimetypes._default_mime_types

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetypes.add_type

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetypes.guess_all_extensions

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetypes.guess_extension

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetypes.guess_type

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetypes.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (files=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### mimetypes.inited

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### mimetypes.read_mime_types

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (file)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- mimetypes.MimeTypes - **DECLARES_METHOD** -> mimetypes.MimeTypes.guess_type (Runtime class dictionary)
- mimetypes.MimeTypes - **DECLARES_METHOD** -> mimetypes.MimeTypes.read (Runtime class dictionary)
- mimetypes.MimeTypes - **DECLARES_METHOD** -> mimetypes.MimeTypes.readfp (Runtime class dictionary)
- mimetypes.MimeTypes - **DECLARES_METHOD** -> mimetypes.MimeTypes.guess_all_extensions (Runtime class dictionary)
- mimetypes.MimeTypes - **DECLARES_METHOD** -> mimetypes.MimeTypes.read_windows_registry (Runtime class dictionary)
- mimetypes.MimeTypes - **DECLARES_METHOD** -> mimetypes.MimeTypes.add_type (Runtime class dictionary)
- mimetypes.MimeTypes - **DECLARES_METHOD** -> mimetypes.MimeTypes.guess_extension (Runtime class dictionary)
- mimetypes - **IMPORTS** -> _winreg (Runtime module namespace reference)
- mimetypes - **IMPORTS** -> posixpath (Runtime module namespace reference)
- mimetypes - **IMPORTS** -> sys (Runtime module namespace reference)
- mimetypes - **IMPORTS** -> urllib (Runtime module namespace reference)
- mimetypes - **IMPORTS** -> os (Runtime module namespace reference)