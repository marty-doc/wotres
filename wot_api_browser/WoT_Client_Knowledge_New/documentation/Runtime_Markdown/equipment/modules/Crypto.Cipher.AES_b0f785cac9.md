# Crypto.Cipher.AES

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Crypto.Cipher.AES
- **Objects:** 16
- **Updated:** 2026-12-02 10:56:47

## Objects

### Crypto.Cipher.AES

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/Crypto/Cipher/AES.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AESCipher", 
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
    "_AES", 
    "_AESNI", 
    "block_size", 
    "blockalgo", 
    "cpuid", 
    "key_size", 
    "new", 
    "sys"
  ]
}

### Crypto.Cipher.AES.AESCipher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "Crypto.Cipher.blockalgo.BlockAlgo"
  ]
}

### Crypto.Cipher.AES.MODE_CBC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_CCM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_CFB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_CTR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_EAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_ECB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_GCM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_OFB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_OPENPGP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_PGP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES.MODE_SIV

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios

### Crypto.Cipher.AES._AESNI

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### Crypto.Cipher.AES.block_size

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### Crypto.Cipher.AES.new

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- Crypto.Cipher.AES.AESCipher - **INHERITS** -> Crypto.Cipher.blockalgo.BlockAlgo (Runtime class __bases__)
- Crypto.Cipher.AES - **IMPORTS** -> sys (Runtime module namespace reference)
- Crypto.Cipher.AES - **IMPORTS** -> Crypto.Util.cpuid (Runtime module namespace reference)
- Crypto.Cipher.AES - **IMPORTS** -> Crypto.Cipher._AES (Runtime module namespace reference)
- Crypto.Cipher.AES - **IMPORTS** -> Crypto.Cipher.blockalgo (Runtime module namespace reference)