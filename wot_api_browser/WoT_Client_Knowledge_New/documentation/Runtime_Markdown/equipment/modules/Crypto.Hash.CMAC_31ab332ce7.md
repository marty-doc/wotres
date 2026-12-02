# Crypto.Hash.CMAC

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Crypto.Hash.CMAC
- **Objects:** 46
- **Updated:** 2026-12-02 10:56:48

## Objects

### Crypto.Hash.CMAC

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/Crypto/Hash/CMAC.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BytesIO", 
    "CMAC", 
    "_SmoothMAC", 
    "_shift_bytes", 
    "b", 
    "bchr", 
    "bord", 
    "bstr", 
    "bytes_to_long", 
    "digest_size", 
    "long_to_bytes", 
    "new", 
    "strxor", 
    "sys", 
    "tobytes", 
    "tostr", 
    "unhexlify"
  ]
}

### Crypto.Hash.CMAC.BytesIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "close", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "seek", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### Crypto.Hash.CMAC.BytesIO.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.isatty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.tell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.BytesIO.writelines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.BytesIO"
}

### Crypto.Hash.CMAC.CMAC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_digest", 
    "_update", 
    "copy", 
    "digest", 
    "digest_size", 
    "hexdigest", 
    "hexverify", 
    "update", 
    "verify"
  ], 
  "bases": [
    "Crypto.Hash.CMAC._SmoothMAC"
  ]
}

### Crypto.Hash.CMAC.CMAC._digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, last_data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data_block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.hexdigest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.hexverify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hex_mac_tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC.CMAC.verify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mac_tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC.CMAC"
}

### Crypto.Hash.CMAC._SmoothMAC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_deep_copy", 
    "_digest", 
    "_update", 
    "can_reduce", 
    "digest", 
    "get_len", 
    "update", 
    "zero_pad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Crypto.Hash.CMAC._SmoothMAC._deep_copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC._digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, left_data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data_block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.can_reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.get_len

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._SmoothMAC.zero_pad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.CMAC._SmoothMAC"
}

### Crypto.Hash.CMAC._shift_bytes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.b

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.bchr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.bord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.bstr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.bytes_to_long

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.digest_size

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### Crypto.Hash.CMAC.long_to_bytes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.new

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.strxor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

strxor(a:str, b:str) -> str

Return a XOR b.  Both a and b must have the same length.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.tobytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.tostr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.CMAC.unhexlify

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

a2b_hex(hexstr) -> s; Binary data of hexadecimal representation.

hexstr must contain an even number of hex digits (upper or lower case).
This function is also available as "unhexlify()"

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- Crypto.Hash.CMAC.CMAC - **INHERITS** -> Crypto.Hash.CMAC._SmoothMAC (Runtime class __bases__)
- Crypto.Hash.CMAC.CMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC.CMAC._update (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC.CMAC.verify (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC.CMAC.update (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC.CMAC.hexdigest (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC.CMAC._digest (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC.CMAC.digest (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC.CMAC.copy (Runtime class dictionary)
- Crypto.Hash.CMAC.CMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC.CMAC.hexverify (Runtime class dictionary)
- Crypto.Hash.CMAC - **IMPORTS** -> sys (Runtime module namespace reference)
- Crypto.Hash.CMAC._SmoothMAC - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Crypto.Hash.CMAC._SmoothMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC._SmoothMAC._digest (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC._SmoothMAC._update (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC._SmoothMAC.get_len (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC._SmoothMAC._deep_copy (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC._SmoothMAC.update (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC._SmoothMAC.zero_pad (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC._SmoothMAC.can_reduce (Runtime class dictionary)
- Crypto.Hash.CMAC._SmoothMAC - **DECLARES_METHOD** -> Crypto.Hash.CMAC._SmoothMAC.digest (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.isatty (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.truncate (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.read (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.writelines (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.readlines (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.next (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.write (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.flush (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.close (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.readline (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.seek (Runtime class dictionary)
- Crypto.Hash.CMAC.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.CMAC.BytesIO.tell (Runtime class dictionary)