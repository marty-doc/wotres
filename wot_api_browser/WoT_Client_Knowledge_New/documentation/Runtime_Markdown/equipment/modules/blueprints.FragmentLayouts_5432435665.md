# blueprints.FragmentLayouts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/blueprints.FragmentLayouts
- **Objects:** 65
- **Updated:** 2026-12-02 10:57:51

## Objects

### blueprints.FragmentLayouts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/blueprints/FragmentLayouts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BitArray", 
    "BitCoder", 
    "Layout", 
    "absolute_import", 
    "long", 
    "xrange"
  ]
}

### blueprints.FragmentLayouts.BitArray

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "_append", 
    "_append_lsb0", 
    "_append_msb0", 
    "_delete", 
    "_insert", 
    "_overwrite", 
    "_prepend", 
    "_rol", 
    "_rol_msb0", 
    "_ror", 
    "_ror_msb0", 
    "append", 
    "bin", 
    "bool", 
    "bytes", 
    "byteswap", 
    "clear", 
    "copy", 
    "float", 
    "floatbe", 
    "floatle", 
    "floatne", 
    "hex", 
    "insert", 
    "int", 
    "intbe", 
    "intle", 
    "intne", 
    "invert", 
    "oct", 
    "overwrite", 
    "prepend", 
    "replace", 
    "reverse", 
    "rol", 
    "ror", 
    "se", 
    "set", 
    "sie", 
    "ue", 
    "uie", 
    "uint", 
    "uintbe", 
    "uintle", 
    "uintne"
  ], 
  "bases": [
    "bitstring.Bits"
  ]
}

### blueprints.FragmentLayouts.BitArray._append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._append_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._append_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._insert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._overwrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._prepend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._rol

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._rol_msb0

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._ror

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray._ror_msb0

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.bin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a binary string. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.bool

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a bool (True or False). Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.bytes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a ordinary string. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.float

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a floating point number. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.floatbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a big-endian floating point number. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.floatle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a little-endian floating point number. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.floatne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a native-endian floating point number. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.hex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a hexadecimal string. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.insert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.int

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement signed int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.intbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement big-endian signed int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.intle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement little-endian signed int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.intne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement native-endian signed int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.invert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.oct

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an octal string. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.overwrite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.prepend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.replace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.rol

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.ror

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.se

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a signed exponential-Golomb code. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.sie

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a signed interleaved exponential-Golomb code. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.ue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an unsigned exponential-Golomb code. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.uie

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an unsigned interleaved exponential-Golomb code. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.uint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement unsigned int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.uintbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement big-endian unsigned int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.uintle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement little-endian unsigned int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitArray.uintne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement native-endian unsigned int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "blueprints.FragmentLayouts.BitArray"
}

### blueprints.FragmentLayouts.BitCoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "checkFit", 
    "emplace", 
    "extract", 
    "mask"
  ], 
  "bases": []
}

### blueprints.FragmentLayouts.BitCoder.checkFit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldIndex, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitCoder"
}

### blueprints.FragmentLayouts.BitCoder.emplace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitCoder"
}

### blueprints.FragmentLayouts.BitCoder.extract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bitField)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitCoder"
}

### blueprints.FragmentLayouts.BitCoder.mask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.BitCoder"
}

### blueprints.FragmentLayouts.Layout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "LAYOUTS", 
    "_Layout__checkParams", 
    "_Layout__numberOfSetBits", 
    "asInt", 
    "calcEmptyfromInt", 
    "calcFilledfromInt", 
    "columns", 
    "emptyCount", 
    "filledCount", 
    "fromInt", 
    "layoutData", 
    "rows", 
    "stamps"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### blueprints.FragmentLayouts.Layout._Layout__checkParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedLayout, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.Layout"
}

### blueprints.FragmentLayouts.Layout._Layout__numberOfSetBits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.Layout"
}

### blueprints.FragmentLayouts.Layout.asInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.Layout"
}

### blueprints.FragmentLayouts.Layout.calcEmptyfromInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, packedLayout, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.Layout"
}

### blueprints.FragmentLayouts.Layout.calcFilledfromInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, packedLayout, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.Layout"
}

### blueprints.FragmentLayouts.Layout.emptyCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentLayouts.Layout"
}

### blueprints.FragmentLayouts.Layout.filledCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "blueprints.FragmentLayouts.Layout"
}

### blueprints.FragmentLayouts.Layout.fromInt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.Layout"
}

### blueprints.FragmentLayouts.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### blueprints.FragmentLayouts.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.long"
}

### blueprints.FragmentLayouts.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "blueprints.FragmentLayouts.long"
}

### blueprints.FragmentLayouts.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- blueprints.FragmentLayouts.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- blueprints.FragmentLayouts.BitArray - **INHERITS** -> bitstring.Bits (Runtime class __bases__)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.set (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.rol (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.intle (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.int (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.float (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.intne (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._rol (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.replace (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._ror (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._delete (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.uie (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.ror (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.append (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._append (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._append_msb0 (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.intbe (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.invert (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.hex (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.floatne (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.prepend (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.floatle (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.bool (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.sie (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.uintle (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.uintne (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.floatbe (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.oct (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.bin (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.insert (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.overwrite (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._insert (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.ue (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.uint (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.uintbe (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._append_lsb0 (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.copy (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._rol_msb0 (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._ror_msb0 (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.reverse (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.clear (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.bytes (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._overwrite (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray.byteswap (Runtime class dictionary)
- blueprints.FragmentLayouts.BitArray - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.BitArray.se (Runtime property descriptor)
- blueprints.FragmentLayouts.BitArray - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitArray._prepend (Runtime class dictionary)
- blueprints.FragmentLayouts.Layout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- blueprints.FragmentLayouts.Layout - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.Layout.filledCount (Runtime property descriptor)
- blueprints.FragmentLayouts.Layout - **DECLARES_METHOD** -> blueprints.FragmentLayouts.Layout._Layout__numberOfSetBits (Runtime class dictionary)
- blueprints.FragmentLayouts.Layout - **DECLARES_METHOD** -> blueprints.FragmentLayouts.Layout.fromInt (Runtime class dictionary)
- blueprints.FragmentLayouts.Layout - **DECLARES_METHOD** -> blueprints.FragmentLayouts.Layout.calcFilledfromInt (Runtime class dictionary)
- blueprints.FragmentLayouts.Layout - **DECLARES_METHOD** -> blueprints.FragmentLayouts.Layout._Layout__checkParams (Runtime class dictionary)
- blueprints.FragmentLayouts.Layout - **DECLARES_METHOD** -> blueprints.FragmentLayouts.Layout.calcEmptyfromInt (Runtime class dictionary)
- blueprints.FragmentLayouts.Layout - **DECLARES_PROPERTY** -> blueprints.FragmentLayouts.Layout.emptyCount (Runtime property descriptor)
- blueprints.FragmentLayouts.Layout - **DECLARES_METHOD** -> blueprints.FragmentLayouts.Layout.asInt (Runtime class dictionary)
- blueprints.FragmentLayouts.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- blueprints.FragmentLayouts.long - **DECLARES_METHOD** -> blueprints.FragmentLayouts.long.conjugate (Runtime class dictionary)
- blueprints.FragmentLayouts.long - **DECLARES_METHOD** -> blueprints.FragmentLayouts.long.bit_length (Runtime class dictionary)
- blueprints.FragmentLayouts.BitCoder - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitCoder.emplace (Runtime class dictionary)
- blueprints.FragmentLayouts.BitCoder - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitCoder.checkFit (Runtime class dictionary)
- blueprints.FragmentLayouts.BitCoder - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitCoder.mask (Runtime class dictionary)
- blueprints.FragmentLayouts.BitCoder - **DECLARES_METHOD** -> blueprints.FragmentLayouts.BitCoder.extract (Runtime class dictionary)