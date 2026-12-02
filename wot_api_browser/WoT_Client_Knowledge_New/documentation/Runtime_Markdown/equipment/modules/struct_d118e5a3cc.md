# struct

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/struct
- **Objects:** 13
- **Updated:** 2026-12-02 11:23:05

## Objects

### struct

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/struct.pyc

**Documentation:**

Functions to convert between Python values and C structs represented
as Python strings. It uses format strings (explained below) as compact
descriptions of the lay-out of the C structs and the intended conversion
to/from Python values.

The optional first format char indicates byte order, size and alignment:
  @: native order, size & alignment (default)
  =: native order, std. size & alignment
  <: little-endian, std. size & alignment
  >: big-endian, std. size & alignment
  !: same as >

The remaining chars indicate types of args and must match exactly;
these can be preceded by a decimal repeat count:
  x: pad byte (no data); c:char; b:signed byte; B:unsigned byte;
  ?: _Bool (requires C99; if not available, char is used instead)
  h:short; H:unsigned short; i:int; I:unsigned int;
  l:long; L:unsigned long; f:float; d:double.
Special cases (preceding decimal count indicates length):
  s:string (array of char); p: pascal string (with count byte).
Special case (only available in native format):
  P:an integer type that is wide enough to hold a pointer.
Special case (not in native mode unless 'long long' in platform C):
  q:long long; Q:unsigned long long
Whitespace between formats is ignored.

The variable struct.error is an exception raised on errors.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Struct", 
    "_clearcache", 
    "calcsize", 
    "error", 
    "pack", 
    "pack_into", 
    "unpack", 
    "unpack_from"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Logging and Diagnostics, Platform and System Integration

### struct.Struct

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Compiled struct object

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "pack", 
    "pack_into", 
    "size", 
    "unpack", 
    "unpack_from"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### struct.Struct.pack

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.pack(v1, v2, ...) -> string

Return a string containing values v1, v2, ... packed according to this
Struct's format. See struct.__doc__ for more on format strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "struct.Struct"
}

### struct.Struct.pack_into

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.pack_into(buffer, offset, v1, v2, ...)

Pack the values v1, v2, ... according to this Struct's format, write 
the packed bytes into the writable buffer buf starting at offset.  Note
that the offset is not an optional argument.  See struct.__doc__ for 
more on format strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "struct.Struct"
}

### struct.Struct.unpack

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.unpack(str) -> (v1, v2, ...)

Return tuple containing values unpacked according to this Struct's format.
Requires len(str) == self.size. See struct.__doc__ for more on format
strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "struct.Struct"
}

### struct.Struct.unpack_from

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.unpack_from(buffer[, offset]) -> (v1, v2, ...)

Return tuple containing values unpacked according to this Struct's format.
Unlike unpack, unpack_from can unpack values from any object supporting
the buffer API, not just str. Requires len(buffer[offset:]) >= self.size.
See struct.__doc__ for more on format strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "struct.Struct"
}

### struct._clearcache

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Clear the internal cache.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### struct.calcsize

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Return size of C struct described by format string fmt.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### struct.error

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### struct.pack

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Return string containing values v1, v2, ... packed according to fmt.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### struct.pack_into

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Pack the values v1, v2, ... according to fmt.
Write the packed bytes into the writable buffer buf starting at offset.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### struct.unpack

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Unpack the string containing packed C structure data, according to fmt.
Requires len(string) == calcsize(fmt).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### struct.unpack_from

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Unpack the buffer, containing packed C structure data, according to
fmt, starting at offset. Requires len(buffer[offset:]) >= calcsize(fmt).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- struct.Struct - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- struct.Struct - **DECLARES_METHOD** -> struct.Struct.pack_into (Runtime class dictionary)
- struct.Struct - **DECLARES_METHOD** -> struct.Struct.pack (Runtime class dictionary)
- struct.Struct - **DECLARES_METHOD** -> struct.Struct.unpack (Runtime class dictionary)
- struct.Struct - **DECLARES_METHOD** -> struct.Struct.unpack_from (Runtime class dictionary)
- struct.error - **INHERITS** -> exceptions.Exception (Runtime class __bases__)