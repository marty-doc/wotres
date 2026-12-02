# future.moves.urllib.response

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/future.moves.urllib.response
- **Objects:** 12
- **Updated:** 2026-12-02 11:00:00

## Objects

### future.moves.urllib.response

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/moves/urllib/response.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "PY3", 
    "addbase", 
    "addclosehook", 
    "addinfo", 
    "addinfourl", 
    "standard_library"
  ]
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addbase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "close"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addbase.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.response.addbase"
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addclosehook

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "close"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addclosehook.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.response.addclosehook"
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addinfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addinfo.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.response.addinfo"
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addinfourl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getcode", 
    "geturl", 
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addinfourl.getcode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.response.addinfourl"
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addinfourl.geturl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.response.addinfourl"
}

**Additional Topics:** Equipment and Consumables

### future.moves.urllib.response.addinfourl.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.moves.urllib.response.addinfourl"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- future.moves.urllib.response - **IMPORTS** -> future.standard_library (Runtime module namespace reference)
- future.moves.urllib.response.addclosehook - **INHERITS** -> urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response.addclosehook - **DECLARES_METHOD** -> future.moves.urllib.response.addclosehook.close (Runtime class dictionary)
- future.moves.urllib.response.addbase - **DECLARES_METHOD** -> future.moves.urllib.response.addbase.close (Runtime class dictionary)
- future.moves.urllib.response.addinfo - **INHERITS** -> urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response.addinfo - **DECLARES_METHOD** -> future.moves.urllib.response.addinfo.info (Runtime class dictionary)
- future.moves.urllib.response.addinfourl - **INHERITS** -> urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response.addinfourl - **DECLARES_METHOD** -> future.moves.urllib.response.addinfourl.info (Runtime class dictionary)
- future.moves.urllib.response.addinfourl - **DECLARES_METHOD** -> future.moves.urllib.response.addinfourl.geturl (Runtime class dictionary)
- future.moves.urllib.response.addinfourl - **DECLARES_METHOD** -> future.moves.urllib.response.addinfourl.getcode (Runtime class dictionary)