# Crypto.Cipher.blockalgo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Crypto.Cipher.blockalgo
- **Objects:** 76
- **Updated:** 2026-12-02 10:56:47

## Objects

### Crypto.Cipher.blockalgo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/Crypto/Cipher/blockalgo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BlockAlgo", 
    "BytesIO", 
    "CMAC", 
    "Counter", 
    "Crypto", 
    "MODE_CBC", 
    "MODE_CCM", 
    "MODE_CFB", 
    "MODE_CTR", 
    "MODE_EAX", 
    "MODE_ECB", 
    "MODE_GCM", 
    "MODE_OFB", 
    "MODE_OPENPGP", 
    "MODE_PGP", 
    "MODE_SIV", 
    "_CBCMAC", 
    "_GHASH", 
    "_S2V", 
    "_SmoothMAC", 
    "_getParameter", 
    "b", 
    "bchr", 
    "bord", 
    "bstr", 
    "bytes_to_long", 
    "galois", 
    "long_to_bytes", 
    "strxor", 
    "sys", 
    "tobytes", 
    "tostr", 
    "unhexlify"
  ]
}

### Crypto.Cipher.blockalgo.BlockAlgo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_compute_mac", 
    "_siv_ctr_cipher", 
    "_start_PGP", 
    "_start_ccm", 
    "_start_eax", 
    "_start_gcm", 
    "_start_siv", 
    "decrypt", 
    "decrypt_and_verify", 
    "digest", 
    "encrypt", 
    "encrypt_and_digest", 
    "hexdigest", 
    "hexverify", 
    "update", 
    "verify"
  ], 
  "bases": []
}

### Crypto.Cipher.blockalgo.BlockAlgo._compute_mac

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._siv_ctr_cipher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_PGP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factory, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_ccm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_eax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factory, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_gcm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factory, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo._start_siv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factory, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.decrypt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ciphertext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.decrypt_and_verify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ciphertext, mac_tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.encrypt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plaintext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.encrypt_and_digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plaintext)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.hexdigest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.hexverify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hex_mac_tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, assoc_data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BlockAlgo.verify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mac_tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BlockAlgo"
}

### Crypto.Cipher.blockalgo.BytesIO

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

### Crypto.Cipher.blockalgo.BytesIO.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.isatty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.tell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.BytesIO.writelines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo.BytesIO"
}

### Crypto.Cipher.blockalgo.MODE_CBC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_CCM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_CFB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_CTR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_EAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_ECB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_GCM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_OFB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_OPENPGP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_PGP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo.MODE_SIV

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.blockalgo._CBCMAC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_digest", 
    "_ignite", 
    "_update"
  ], 
  "bases": [
    "Crypto.Hash.CMAC._SmoothMAC"
  ]
}

### Crypto.Cipher.blockalgo._CBCMAC._digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, left_data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC"
}

### Crypto.Cipher.blockalgo._CBCMAC._ignite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC"
}

### Crypto.Cipher.blockalgo._CBCMAC._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block_data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._CBCMAC"
}

### Crypto.Cipher.blockalgo._GHASH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_digest", 
    "_update", 
    "copy"
  ], 
  "bases": [
    "Crypto.Hash.CMAC._SmoothMAC"
  ]
}

### Crypto.Cipher.blockalgo._GHASH._digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, left_data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._GHASH"
}

### Crypto.Cipher.blockalgo._GHASH._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block_data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._GHASH"
}

### Crypto.Cipher.blockalgo._GHASH.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._GHASH"
}

### Crypto.Cipher.blockalgo._S2V

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_double", 
    "derive", 
    "new", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Crypto.Cipher.blockalgo._S2V._double

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._S2V"
}

### Crypto.Cipher.blockalgo._S2V.derive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._S2V"
}

### Crypto.Cipher.blockalgo._S2V.new

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, ciphermod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._S2V"
}

### Crypto.Cipher.blockalgo._S2V.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._S2V"
}

### Crypto.Cipher.blockalgo._SmoothMAC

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

### Crypto.Cipher.blockalgo._SmoothMAC._deep_copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC._digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, left_data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data_block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.can_reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.digest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.get_len

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._SmoothMAC.zero_pad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Cipher.blockalgo._SmoothMAC"
}

### Crypto.Cipher.blockalgo._getParameter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.b

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.bchr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.bord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.bstr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.bytes_to_long

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.long_to_bytes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.strxor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

strxor(a:str, b:str) -> str

Return a XOR b.  Both a and b must have the same length.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.tobytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.tostr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Cipher.blockalgo.unhexlify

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

- Crypto.Cipher.blockalgo._CBCMAC - **INHERITS** -> Crypto.Hash.CMAC._SmoothMAC (Runtime class __bases__)
- Crypto.Cipher.blockalgo._CBCMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._CBCMAC._digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo._CBCMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._CBCMAC._update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._CBCMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._CBCMAC._ignite (Runtime class dictionary)
- Crypto.Cipher.blockalgo - **IMPORTS** -> Crypto.Util.Counter (Runtime module namespace reference)
- Crypto.Cipher.blockalgo - **IMPORTS** -> Crypto (Runtime module namespace reference)
- Crypto.Cipher.blockalgo - **IMPORTS** -> sys (Runtime module namespace reference)
- Crypto.Cipher.blockalgo._S2V - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Crypto.Cipher.blockalgo._S2V - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._S2V.derive (Runtime class dictionary)
- Crypto.Cipher.blockalgo._S2V - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._S2V._double (Runtime class dictionary)
- Crypto.Cipher.blockalgo._S2V - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._S2V.new (Runtime class dictionary)
- Crypto.Cipher.blockalgo._S2V - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._S2V.update (Runtime class dictionary)
- Crypto.Cipher.blockalgo - **IMPORTS** -> Crypto.Hash.CMAC (Runtime module namespace reference)
- Crypto.Cipher.blockalgo._GHASH - **INHERITS** -> Crypto.Hash.CMAC._SmoothMAC (Runtime class __bases__)
- Crypto.Cipher.blockalgo._GHASH - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._GHASH._digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo._GHASH - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._GHASH._update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._GHASH - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._GHASH.copy (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo._start_siv (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.encrypt_and_digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo._start_PGP (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.verify (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.decrypt (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.update (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.hexdigest (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.hexverify (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo._start_eax (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo._start_ccm (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo._compute_mac (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo._siv_ctr_cipher (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.decrypt_and_verify (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.encrypt (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo._start_gcm (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BlockAlgo - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BlockAlgo.digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Crypto.Cipher.blockalgo._SmoothMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._SmoothMAC._digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._SmoothMAC._update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._SmoothMAC.get_len (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._SmoothMAC._deep_copy (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._SmoothMAC.update (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._SmoothMAC.zero_pad (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._SmoothMAC.can_reduce (Runtime class dictionary)
- Crypto.Cipher.blockalgo._SmoothMAC - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo._SmoothMAC.digest (Runtime class dictionary)
- Crypto.Cipher.blockalgo - **IMPORTS** -> Crypto.Util.galois (Runtime module namespace reference)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.isatty (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.truncate (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.read (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.writelines (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.readlines (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.next (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.write (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.flush (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.close (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.readline (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.seek (Runtime class dictionary)
- Crypto.Cipher.blockalgo.BytesIO - **DECLARES_METHOD** -> Crypto.Cipher.blockalgo.BytesIO.tell (Runtime class dictionary)