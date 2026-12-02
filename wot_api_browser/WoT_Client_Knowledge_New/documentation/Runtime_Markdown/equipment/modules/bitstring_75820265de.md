# bitstring

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/bitstring
- **Objects:** 350
- **Updated:** 2026-12-02 10:57:51

## Objects

### bitstring

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/bitstring-3.1.9/bitstring.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "BIT_COUNT", 
    "BRACKET_RE", 
    "BYTE_REVERSAL_DICT", 
    "BitArray", 
    "BitStream", 
    "BitString", 
    "Bits", 
    "ByteAlignError", 
    "ByteStore", 
    "CACHE_SIZE", 
    "ConstBitArray", 
    "ConstBitStream", 
    "ConstByteStore", 
    "CreationError", 
    "DEFAULT_UINT", 
    "Error", 
    "INIT_NAMES", 
    "InterpretError", 
    "LEADING_OCT_CHARS", 
    "LITERAL_RE", 
    "MAX_CHARS", 
    "MULTIPLICATIVE_RE", 
    "MmapByteArray", 
    "OCT_TO_BITS", 
    "PACK_CODE_SIZE", 
    "REPLACEMENTS_BE", 
    "REPLACEMENTS_LE", 
    "ReadError", 
    "STRUCT_PACK_RE", 
    "STRUCT_SPLIT_RE", 
    "TOKEN_RE", 
    "_debug", 
    "_lsb0", 
    "_switch_lsb0_methods", 
    "_tokenname_to_initialiser", 
    "array", 
    "binascii", 
    "bytealigned", 
    "byteorder", 
    "collections", 
    "collectionsAbc", 
    "copy", 
    "equal", 
    "expand_brackets", 
    "i", 
    "init_with_length_and_offset", 
    "init_with_length_only", 
    "init_without_length_or_offset", 
    "io", 
    "main", 
    "mmap", 
    "name_to_read", 
    "numbers", 
    "offsetcopy", 
    "operator", 
    "os", 
    "pack", 
    "re", 
    "set_lsb0", 
    "set_msb0", 
    "struct", 
    "structparser", 
    "sys", 
    "tidy_input_string", 
    "tokenparser"
  ]
}

### bitstring.BitArray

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

### bitstring.BitArray._append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._append_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._append_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._insert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._overwrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._prepend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._rol

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._rol_msb0

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._ror

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._ror_msb0

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.bin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a binary string. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.bool

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a bool (True or False). Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.bytes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a ordinary string. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.float

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a floating point number. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.floatbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a big-endian floating point number. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.floatle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a little-endian floating point number. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.floatne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a native-endian floating point number. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.hex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a hexadecimal string. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.insert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.int

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement signed int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.intbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement big-endian signed int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.intle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement little-endian signed int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.intne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement native-endian signed int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.invert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.oct

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an octal string. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.overwrite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.prepend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.replace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.rol

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.ror

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.se

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a signed exponential-Golomb code. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.sie

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a signed interleaved exponential-Golomb code. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.ue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an unsigned exponential-Golomb code. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uie

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an unsigned interleaved exponential-Golomb code. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement unsigned int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uintbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement big-endian unsigned int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uintle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement little-endian unsigned int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uintne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement native-endian unsigned int. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.Bits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 188, 
  "attribute_names": [
    "_addleft", 
    "_addright", 
    "_assertsanity", 
    "_clear", 
    "_converttobitstring", 
    "_copy", 
    "_datastore", 
    "_delete_lsb0", 
    "_delete_msb0", 
    "_ensureinmemory", 
    "_find", 
    "_find_lsb0", 
    "_find_msb0", 
    "_findbytes", 
    "_findregex", 
    "_getbin", 
    "_getbool", 
    "_getbytes", 
    "_getfloat", 
    "_getfloatle", 
    "_getfloatne", 
    "_gethex", 
    "_getint", 
    "_getintbe", 
    "_getintle", 
    "_getintne", 
    "_getlength", 
    "_getoct", 
    "_getoffset", 
    "_getse", 
    "_getsie", 
    "_getue", 
    "_getuie", 
    "_getuint", 
    "_getuintbe", 
    "_getuintle", 
    "_getuintne", 
    "_iand", 
    "_ilshift", 
    "_imul", 
    "_init_with_token", 
    "_initialise", 
    "_initialise_from_auto", 
    "_inplace_logical_helper", 
    "_insert_lsb0", 
    "_insert_msb0", 
    "_invert", 
    "_invert_all", 
    "_ior", 
    "_irshift", 
    "_ixor", 
    "_offset", 
    "_overwrite_lsb0", 
    "_overwrite_msb0", 
    "_readbin", 
    "_readbits", 
    "_readbool", 
    "_readbytes", 
    "_readfloat", 
    "_readfloatle", 
    "_readfloatne", 
    "_readhex", 
    "_readint", 
    "_readintbe", 
    "_readintle", 
    "_readintne", 
    "_readlist", 
    "_readoct", 
    "_readse", 
    "_readsie", 
    "_readtoken", 
    "_readue", 
    "_readuie", 
    "_readuint", 
    "_readuint_lsb0", 
    "_readuint_msb0", 
    "_readuintbe", 
    "_readuintle", 
    "_readuintne", 
    "_reverse", 
    "_reversebytes", 
    "_set", 
    "_setauto", 
    "_setbin_safe", 
    "_setbin_unsafe", 
    "_setbool", 
    "_setbytes_safe", 
    "_setbytes_unsafe", 
    "_setfile", 
    "_setfloat", 
    "_setfloatle", 
    "_setfloatne", 
    "_sethex", 
    "_setint", 
    "_setintbe", 
    "_setintle", 
    "_setintne", 
    "_setoct", 
    "_setse", 
    "_setsie", 
    "_setue", 
    "_setuie", 
    "_setuint", 
    "_setuintbe", 
    "_setuintle", 
    "_setuintne", 
    "_slice", 
    "_slice_lsb0", 
    "_slice_msb0", 
    "_truncateend", 
    "_truncateleft", 
    "_truncateright", 
    "_truncatestart", 
    "_unset", 
    "_validate_slice", 
    "_validate_slice_lsb0", 
    "_validate_slice_msb0", 
    "all", 
    "any", 
    "bin", 
    "bool", 
    "bytes", 
    "count", 
    "cut", 
    "endswith", 
    "find", 
    "findall", 
    "float", 
    "floatbe", 
    "floatle", 
    "floatne", 
    "hex", 
    "int", 
    "intbe", 
    "intle", 
    "intne", 
    "join", 
    "len", 
    "length", 
    "oct", 
    "rfind", 
    "se", 
    "sie", 
    "split", 
    "startswith", 
    "tobytes", 
    "tofile", 
    "ue", 
    "uie", 
    "uint", 
    "uintbe", 
    "uintle", 
    "uintne", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bitstring.Bits._addleft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._addright

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._assertsanity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._converttobitstring

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._delete_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._delete_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._ensureinmemory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._find

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._find_lsb0

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._find_msb0

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._findbytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bytes_, start, end, bytealigned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._findregex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reg_ex, start, end, bytealigned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getbin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getbool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getbytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getfloat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getfloatle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getfloatne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._gethex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getintbe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getintle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getintne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getlength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getoct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getoffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getsie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuintbe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuintle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuintne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._iand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._ilshift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, n)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._imul

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, n)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._init_with_token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, token_length, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._initialise

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, auto, length, offset, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._initialise_from_auto

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, auto, length, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._inplace_logical_helper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, f)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._insert_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._insert_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._invert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._invert_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._ior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._irshift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, n)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._ixor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._offset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._overwrite_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._overwrite_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readbin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readbits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readbool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readbytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readfloat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readfloatle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readfloatne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readhex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readintbe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readintle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readintne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readlist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt, pos, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readoct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readsie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readtoken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, pos, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuint_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuint_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuintbe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuintle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuintne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._reverse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._reversebytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setauto

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s, length, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbin_safe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, binstring)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbin_unsafe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, binstring)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbytes_safe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbytes_unsafe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, length, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filename, length, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setfloat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setfloatle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setfloatne

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._sethex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hexstring)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setintbe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setintle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setintne

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setoct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, octstring)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setsie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuintbe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuintle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuintne

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._slice_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._slice_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._truncateend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._truncateleft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._truncateright

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._truncatestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._unset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._validate_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

**Additional Topics:** Security and Validation

### bitstring.Bits._validate_slice_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

**Additional Topics:** Security and Validation

### bitstring.Bits._validate_slice_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

**Additional Topics:** Security and Validation

### bitstring.Bits.all

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.any

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.bin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a binary string. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.bool

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a bool (True or False). Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.bytes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a bytes object. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.cut

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.find

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.findall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.float

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a floating point number. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.floatbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a big-endian floating point number. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.floatle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a little-endian floating point number. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.floatne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a native-endian floating point number. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.hex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a hexadecimal string. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.int

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement signed int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.intbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement big-endian signed int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.intle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement little-endian signed int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.intne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement native-endian signed int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.len

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The length of the bitstring in bits. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.length

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The length of the bitstring in bits. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.oct

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an octal string. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.se

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a signed exponential-Golomb code. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.sie

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a signed interleaved exponential-Golomb code. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.tobytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.tofile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, f)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.ue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an unsigned exponential-Golomb code. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uie

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an unsigned interleaved exponential-Golomb code. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement unsigned int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uintbe

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement big-endian unsigned int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uintle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement little-endian unsigned int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uintne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement native-endian unsigned int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.Bits"
}

### bitstring.ByteAlignError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "bitstring.Error"
  ]
}

### bitstring.ByteStore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_invertbit_lsb0", 
    "_invertbit_msb0", 
    "_setbit_lsb0", 
    "_setbit_msb0", 
    "_unsetbit_lsb0", 
    "_unsetbit_msb0", 
    "invertbit", 
    "setbit", 
    "setbyte", 
    "setbyteslice", 
    "unsetbit"
  ], 
  "bases": [
    "bitstring.ConstByteStore"
  ]
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore._invertbit_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore._invertbit_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore._setbit_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore._setbit_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore._unsetbit_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore._unsetbit_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore.invertbit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore.setbit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore.setbyte

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore.setbyteslice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ByteStore.unsetbit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.CACHE_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### bitstring.ConstBitArray

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 188, 
  "attribute_names": [
    "_addleft", 
    "_addright", 
    "_assertsanity", 
    "_clear", 
    "_converttobitstring", 
    "_copy", 
    "_datastore", 
    "_delete_lsb0", 
    "_delete_msb0", 
    "_ensureinmemory", 
    "_find", 
    "_find_lsb0", 
    "_find_msb0", 
    "_findbytes", 
    "_findregex", 
    "_getbin", 
    "_getbool", 
    "_getbytes", 
    "_getfloat", 
    "_getfloatle", 
    "_getfloatne", 
    "_gethex", 
    "_getint", 
    "_getintbe", 
    "_getintle", 
    "_getintne", 
    "_getlength", 
    "_getoct", 
    "_getoffset", 
    "_getse", 
    "_getsie", 
    "_getue", 
    "_getuie", 
    "_getuint", 
    "_getuintbe", 
    "_getuintle", 
    "_getuintne", 
    "_iand", 
    "_ilshift", 
    "_imul", 
    "_init_with_token", 
    "_initialise", 
    "_initialise_from_auto", 
    "_inplace_logical_helper", 
    "_insert_lsb0", 
    "_insert_msb0", 
    "_invert", 
    "_invert_all", 
    "_ior", 
    "_irshift", 
    "_ixor", 
    "_offset", 
    "_overwrite_lsb0", 
    "_overwrite_msb0", 
    "_readbin", 
    "_readbits", 
    "_readbool", 
    "_readbytes", 
    "_readfloat", 
    "_readfloatle", 
    "_readfloatne", 
    "_readhex", 
    "_readint", 
    "_readintbe", 
    "_readintle", 
    "_readintne", 
    "_readlist", 
    "_readoct", 
    "_readse", 
    "_readsie", 
    "_readtoken", 
    "_readue", 
    "_readuie", 
    "_readuint", 
    "_readuint_lsb0", 
    "_readuint_msb0", 
    "_readuintbe", 
    "_readuintle", 
    "_readuintne", 
    "_reverse", 
    "_reversebytes", 
    "_set", 
    "_setauto", 
    "_setbin_safe", 
    "_setbin_unsafe", 
    "_setbool", 
    "_setbytes_safe", 
    "_setbytes_unsafe", 
    "_setfile", 
    "_setfloat", 
    "_setfloatle", 
    "_setfloatne", 
    "_sethex", 
    "_setint", 
    "_setintbe", 
    "_setintle", 
    "_setintne", 
    "_setoct", 
    "_setse", 
    "_setsie", 
    "_setue", 
    "_setuie", 
    "_setuint", 
    "_setuintbe", 
    "_setuintle", 
    "_setuintne", 
    "_slice", 
    "_slice_lsb0", 
    "_slice_msb0", 
    "_truncateend", 
    "_truncateleft", 
    "_truncateright", 
    "_truncatestart", 
    "_unset", 
    "_validate_slice", 
    "_validate_slice_lsb0", 
    "_validate_slice_msb0", 
    "all", 
    "any", 
    "bin", 
    "bool", 
    "bytes", 
    "count", 
    "cut", 
    "endswith", 
    "find", 
    "findall", 
    "float", 
    "floatbe", 
    "floatle", 
    "floatne", 
    "hex", 
    "int", 
    "intbe", 
    "intle", 
    "intne", 
    "join", 
    "len", 
    "length", 
    "oct", 
    "rfind", 
    "se", 
    "sie", 
    "split", 
    "startswith", 
    "tobytes", 
    "tofile", 
    "ue", 
    "uie", 
    "uint", 
    "uintbe", 
    "uintle", 
    "uintne", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bitstring.ConstBitArray._addleft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._addright

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._assertsanity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._converttobitstring

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._find

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._find_msb0

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._findregex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reg_ex, start, end, bytealigned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getbool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getfloat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getfloatne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._gethex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getintbe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getintle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getintne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getsie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuintbe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuintne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._iand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._imul

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, n)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._init_with_token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, token_length, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._initialise_from_auto

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, auto, length, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._inplace_logical_helper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, f)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._insert_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._invert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._invert_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._ior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._overwrite_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readbool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readfloat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readfloatle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readhex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readintbe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readintle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readlist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt, pos, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readsie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readtoken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, pos, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuint_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuint_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuintbe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuintle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuintne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, length, start)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setauto

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s, length, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbin_safe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, binstring)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbin_unsafe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, binstring)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbytes_safe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbytes_unsafe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, length, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setfloat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setfloatle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setintbe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setintle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setsie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuintbe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuintle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuintne

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._slice_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._truncateend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._truncateright

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._validate_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

**Additional Topics:** Security and Validation

### bitstring.ConstBitArray._validate_slice_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

**Additional Topics:** Security and Validation

### bitstring.ConstBitArray._validate_slice_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

**Additional Topics:** Security and Validation

### bitstring.ConstBitArray.all

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.bin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a binary string. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.bytes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a bytes object. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.cut

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.find

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.findall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.float

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a floating point number. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.floatne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a native-endian floating point number. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.hex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a hexadecimal string. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.intle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement little-endian signed int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.intne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement native-endian signed int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.len

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The length of the bitstring in bits. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.length

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The length of the bitstring in bits. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.oct

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as an octal string. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.tobytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.tofile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, f)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.uintle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement little-endian unsigned int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.uintne

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The bitstring as a two's complement native-endian unsigned int. Read only.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitStream

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_clear", 
    "_getbitpos", 
    "_getbytepos", 
    "_pos", 
    "_setbitpos", 
    "_setbytepos", 
    "bitpos", 
    "bytealign", 
    "bytepos", 
    "peek", 
    "peeklist", 
    "pos", 
    "read", 
    "readlist", 
    "readto"
  ], 
  "bases": [
    "bitstring.Bits"
  ]
}

### bitstring.ConstBitStream._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream._getbitpos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream._getbytepos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream._setbitpos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream._setbytepos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bytepos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.bitpos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The position in the bitstring in bits. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.bytealign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.bytepos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The position in the bitstring in bytes. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.peek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.peeklist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.pos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

The position in the bitstring in bits. Read and write.

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.readlist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.readto

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstByteStore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_appendstore", 
    "_getbit_lsb0", 
    "_getbit_msb0", 
    "_prependstore", 
    "_rawarray", 
    "bitlength", 
    "bytelength", 
    "byteoffset", 
    "getbit", 
    "getbyte", 
    "getbyteslice", 
    "offset", 
    "rawbytes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore._appendstore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, store)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore._getbit_lsb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore._getbit_msb0

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore._prependstore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, store)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore.bytelength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore.byteoffset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore.getbit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore.getbyte

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore.getbyteslice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.ConstByteStore.rawbytes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstByteStore"
}

**Additional Topics:** Store and Purchases

### bitstring.CreationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "bitstring.Error", 
    "exceptions.ValueError"
  ]
}

### bitstring.Error

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### bitstring.LEADING_OCT_CHARS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### bitstring.MAX_CHARS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

250

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### bitstring.MmapByteArray

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "bytelength", 
    "byteoffset", 
    "filelength", 
    "filemap", 
    "source"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bitstring._debug

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### bitstring._lsb0

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### bitstring._switch_lsb0_methods

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsb0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bitstring.bytealigned

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### bitstring.expand_brackets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bitstring.main

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bitstring.pack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fmt, *values, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bitstring.set_msb0

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (v=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bitstring.structparser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bitstring.tidy_input_string

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Controls and Input

### bitstring.tokenparser

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- bitstring - **IMPORTS** -> io (Runtime module namespace reference)
- bitstring.BitArray - **INHERITS** -> bitstring.Bits (Runtime class __bases__)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.set (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.rol (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.intle (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.int (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.float (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.intne (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._rol (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.replace (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._ror (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._delete (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.uie (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.ror (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.append (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._append (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._append_msb0 (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.intbe (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.invert (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.hex (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.floatne (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.prepend (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.floatle (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.bool (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.sie (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.uintle (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.uintne (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.floatbe (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.oct (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.bin (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.insert (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.overwrite (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._insert (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.ue (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.uint (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.uintbe (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._append_lsb0 (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.copy (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._rol_msb0 (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._ror_msb0 (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.reverse (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.clear (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.bytes (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._overwrite (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray.byteswap (Runtime class dictionary)
- bitstring.BitArray - **DECLARES_PROPERTY** -> bitstring.BitArray.se (Runtime property descriptor)
- bitstring.BitArray - **DECLARES_METHOD** -> bitstring.BitArray._prepend (Runtime class dictionary)
- bitstring - **IMPORTS** -> numbers (Runtime module namespace reference)
- bitstring - **IMPORTS** -> operator (Runtime module namespace reference)
- bitstring - **IMPORTS** -> array (Runtime module namespace reference)
- bitstring.Bits - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readintle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._converttobitstring (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getse (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.find (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.all (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._find (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setfloatle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readse (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getuint (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readuintbe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.cut (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._find_msb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setuintbe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._iand (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.intle (Runtime property descriptor)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.uintle (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setuintne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getintbe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.oct (Runtime property descriptor)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.bin (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.startswith (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readuintne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._truncateright (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._addright (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._validate_slice_msb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.bytes (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._assertsanity (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setbool (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getfloat (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._slice (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._addleft (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setue (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readbool (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setsie (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._invert (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getuie (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._truncateend (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readue (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.intne (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._slice_lsb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.tofile (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readsie (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readhex (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getintle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setfloat (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._validate_slice (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readuint_msb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.findall (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readuintle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setuintle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readintbe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.uintne (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setintbe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._initialise_from_auto (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._validate_slice_lsb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.len (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readuint_lsb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.tobytes (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.unpack (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._imul (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getfloatne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._init_with_token (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setuie (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._copy (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._invert_all (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._insert_lsb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setbytes_unsafe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.rfind (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._ior (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getbool (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.length (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setbin_unsafe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getuintbe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readlist (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setbin_safe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getsie (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.float (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readtoken (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._findregex (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getintne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readfloatle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._overwrite_lsb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getuintne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._gethex (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._inplace_logical_helper (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.hex (Runtime property descriptor)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.floatne (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setintle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readfloat (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getint (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setauto (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setbytes_safe (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readuint (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._sethex (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._initialise (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._clear (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._delete_lsb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setuint (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.floatbe (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.count (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._slice_msb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.join (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getbytes (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._reversebytes (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._reverse (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readbytes (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readoct (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._ilshift (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setoct (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.ue (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._truncatestart (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getfloatle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._set (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._ixor (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setfile (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setse (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.uie (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getuintle (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readintne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.int (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getoct (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setint (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._insert_msb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readfloatne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.endswith (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._irshift (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getoffset (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setfloatne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._delete_msb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._findbytes (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.intbe (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readuie (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getlength (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.floatle (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._overwrite_msb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._setintne (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.bool (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.split (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.sie (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readint (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getue (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits.any (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readbin (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._ensureinmemory (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._getbin (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.uint (Runtime property descriptor)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.uintbe (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._find_lsb0 (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._unset (Runtime class dictionary)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._truncateleft (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits._offset (Runtime property descriptor)
- bitstring.Bits - **DECLARES_METHOD** -> bitstring.Bits._readbits (Runtime class dictionary)
- bitstring.Bits - **DECLARES_PROPERTY** -> bitstring.Bits.se (Runtime property descriptor)
- bitstring.ConstByteStore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bitstring.ConstByteStore - **DECLARES_PROPERTY** -> bitstring.ConstByteStore.bytelength (Runtime property descriptor)
- bitstring.ConstByteStore - **DECLARES_METHOD** -> bitstring.ConstByteStore.getbyte (Runtime class dictionary)
- bitstring.ConstByteStore - **DECLARES_PROPERTY** -> bitstring.ConstByteStore.rawbytes (Runtime property descriptor)
- bitstring.ConstByteStore - **DECLARES_METHOD** -> bitstring.ConstByteStore._getbit_lsb0 (Runtime class dictionary)
- bitstring.ConstByteStore - **DECLARES_METHOD** -> bitstring.ConstByteStore._appendstore (Runtime class dictionary)
- bitstring.ConstByteStore - **DECLARES_METHOD** -> bitstring.ConstByteStore.getbyteslice (Runtime class dictionary)
- bitstring.ConstByteStore - **DECLARES_PROPERTY** -> bitstring.ConstByteStore.byteoffset (Runtime property descriptor)
- bitstring.ConstByteStore - **DECLARES_METHOD** -> bitstring.ConstByteStore.getbit (Runtime class dictionary)
- bitstring.ConstByteStore - **DECLARES_METHOD** -> bitstring.ConstByteStore._getbit_msb0 (Runtime class dictionary)
- bitstring.ConstByteStore - **DECLARES_METHOD** -> bitstring.ConstByteStore._prependstore (Runtime class dictionary)
- bitstring.CreationError - **INHERITS** -> bitstring.Error (Runtime class __bases__)
- bitstring.CreationError - **INHERITS** -> exceptions.ValueError (Runtime class __bases__)
- bitstring - **IMPORTS** -> copy (Runtime module namespace reference)
- bitstring - **IMPORTS** -> struct (Runtime module namespace reference)
- bitstring - **IMPORTS** -> mmap (Runtime module namespace reference)
- bitstring - **IMPORTS** -> binascii (Runtime module namespace reference)
- bitstring.ByteStore - **INHERITS** -> bitstring.ConstByteStore (Runtime class __bases__)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore._unsetbit_lsb0 (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore.unsetbit (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore.invertbit (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore._setbit_lsb0 (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore._unsetbit_msb0 (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore._invertbit_lsb0 (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore.setbyte (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore._invertbit_msb0 (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore.setbit (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore.setbyteslice (Runtime class dictionary)
- bitstring.ByteStore - **DECLARES_METHOD** -> bitstring.ByteStore._setbit_msb0 (Runtime class dictionary)
- bitstring - **IMPORTS** -> re (Runtime module namespace reference)
- bitstring - **IMPORTS** -> collections (Runtime module namespace reference)
- bitstring.ByteAlignError - **INHERITS** -> bitstring.Error (Runtime class __bases__)
- bitstring.ConstBitStream - **INHERITS** -> bitstring.Bits (Runtime class __bases__)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream._getbytepos (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream.peek (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_PROPERTY** -> bitstring.ConstBitStream.bytepos (Runtime property descriptor)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream.read (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_PROPERTY** -> bitstring.ConstBitStream.pos (Runtime property descriptor)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream.readto (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream._getbitpos (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream.readlist (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream.peeklist (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream._setbytepos (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_PROPERTY** -> bitstring.ConstBitStream.bitpos (Runtime property descriptor)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream.bytealign (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream._clear (Runtime class dictionary)
- bitstring.ConstBitStream - **DECLARES_METHOD** -> bitstring.ConstBitStream._setbitpos (Runtime class dictionary)
- bitstring.MmapByteArray - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bitstring - **IMPORTS** -> sys (Runtime module namespace reference)
- bitstring.Error - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- bitstring.ConstBitArray - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readintle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._converttobitstring (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getse (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.find (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.all (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._find (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setfloatle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readse (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getuint (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readuintbe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.cut (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._find_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setuintbe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._iand (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.intle (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.uintle (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setuintne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getintbe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.oct (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.bin (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.startswith (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readuintne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._truncateright (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._addright (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._validate_slice_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.bytes (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._assertsanity (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setbool (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getfloat (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._slice (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._addleft (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setue (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readbool (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setsie (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._invert (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getuie (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._truncateend (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readue (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.intne (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._slice_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.tofile (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readsie (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readhex (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getintle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setfloat (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._validate_slice (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readuint_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.findall (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readuintle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setuintle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readintbe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.uintne (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setintbe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._initialise_from_auto (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._validate_slice_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.len (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readuint_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.tobytes (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.unpack (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._imul (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getfloatne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._init_with_token (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setuie (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._copy (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._invert_all (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._insert_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setbytes_unsafe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.rfind (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._ior (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getbool (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.length (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setbin_unsafe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getuintbe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readlist (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setbin_safe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getsie (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.float (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readtoken (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._findregex (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getintne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readfloatle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._overwrite_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getuintne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._gethex (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._inplace_logical_helper (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.hex (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.floatne (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setintle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readfloat (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getint (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setauto (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setbytes_safe (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readuint (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._sethex (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._initialise (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._clear (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._delete_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setuint (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.floatbe (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.count (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._slice_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.join (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getbytes (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._reversebytes (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._reverse (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readbytes (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readoct (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._ilshift (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setoct (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.ue (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._truncatestart (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getfloatle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._set (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._ixor (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setfile (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setse (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.uie (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getuintle (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readintne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.int (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getoct (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setint (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._insert_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readfloatne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.endswith (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._irshift (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getoffset (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setfloatne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._delete_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._findbytes (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.intbe (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readuie (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getlength (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.floatle (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._overwrite_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._setintne (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.bool (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.split (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.sie (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readint (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getue (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray.any (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readbin (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._ensureinmemory (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._getbin (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.uint (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.uintbe (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._find_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._unset (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._truncateleft (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray._offset (Runtime property descriptor)
- bitstring.ConstBitArray - **DECLARES_METHOD** -> bitstring.ConstBitArray._readbits (Runtime class dictionary)
- bitstring.ConstBitArray - **DECLARES_PROPERTY** -> bitstring.ConstBitArray.se (Runtime property descriptor)
- bitstring.BitStream - **INHERITS** -> bitstring.ConstBitStream (Runtime class __bases__)
- bitstring.BitStream - **INHERITS** -> bitstring.BitArray (Runtime class __bases__)
- bitstring.BitStream - **DECLARES_METHOD** -> bitstring.BitStream.prepend (Runtime class dictionary)
- bitstring - **IMPORTS** -> collections (Runtime module namespace reference)
- bitstring.BitString - **INHERITS** -> bitstring.ConstBitStream (Runtime class __bases__)
- bitstring.BitString - **INHERITS** -> bitstring.BitArray (Runtime class __bases__)
- bitstring.BitString - **DECLARES_METHOD** -> bitstring.BitString.prepend (Runtime class dictionary)
- bitstring - **IMPORTS** -> os (Runtime module namespace reference)
- bitstring.ReadError - **INHERITS** -> bitstring.Error (Runtime class __bases__)
- bitstring.ReadError - **INHERITS** -> exceptions.IndexError (Runtime class __bases__)
- bitstring.InterpretError - **INHERITS** -> bitstring.Error (Runtime class __bases__)
- bitstring.InterpretError - **INHERITS** -> exceptions.ValueError (Runtime class __bases__)