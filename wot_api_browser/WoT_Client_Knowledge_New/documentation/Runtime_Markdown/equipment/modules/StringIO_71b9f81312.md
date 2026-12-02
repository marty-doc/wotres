# StringIO

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/StringIO
- **Objects:** 18
- **Updated:** 2026-12-02 10:57:06

## Objects

### StringIO

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/StringIO.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "EINVAL", 
    "StringIO", 
    "_complain_ifclosed", 
    "test"
  ]
}

### StringIO.EINVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### StringIO.StringIO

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

### StringIO.StringIO.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.isatty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.tell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO.StringIO.writelines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StringIO.StringIO"
}

### StringIO._complain_ifclosed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (closed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### StringIO.test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.isatty (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.truncate (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.read (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.writelines (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.readlines (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.next (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.write (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.flush (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.close (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.readline (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.getvalue (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.seek (Runtime class dictionary)
- StringIO.StringIO - **DECLARES_METHOD** -> StringIO.StringIO.tell (Runtime class dictionary)