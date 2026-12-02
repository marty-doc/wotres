# Crypto.Hash

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Crypto.Hash
- **Objects:** 22
- **Updated:** 2026-12-02 10:56:48

## Objects

### Crypto.Hash

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/Crypto/Hash/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BytesIO", 
    "CMAC", 
    "HMAC", 
    "SHA1", 
    "_new_funcs", 
    "b", 
    "bchr", 
    "bord", 
    "bstr", 
    "new", 
    "sys", 
    "tobytes", 
    "tostr"
  ]
}

### Crypto.Hash.BytesIO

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

### Crypto.Hash.BytesIO.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.isatty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.tell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.BytesIO.writelines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Crypto.Hash.BytesIO"
}

### Crypto.Hash.b

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.bchr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.bord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.bstr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.new

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (algo, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.tobytes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Crypto.Hash.tostr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- Crypto.Hash - **IMPORTS** -> Crypto.Hash.CMAC (Runtime module namespace reference)
- Crypto.Hash - **IMPORTS** -> Crypto.Hash.SHA1 (Runtime module namespace reference)
- Crypto.Hash - **IMPORTS** -> sys (Runtime module namespace reference)
- Crypto.Hash - **IMPORTS** -> Crypto.Hash.HMAC (Runtime module namespace reference)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.isatty (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.truncate (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.read (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.writelines (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.readlines (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.next (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.write (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.flush (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.close (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.readline (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.seek (Runtime class dictionary)
- Crypto.Hash.BytesIO - **DECLARES_METHOD** -> Crypto.Hash.BytesIO.tell (Runtime class dictionary)