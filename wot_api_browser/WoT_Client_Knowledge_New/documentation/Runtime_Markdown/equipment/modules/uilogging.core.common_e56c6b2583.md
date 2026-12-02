# uilogging.core.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.core.common
- **Objects:** 10
- **Updated:** 2026-12-02 11:23:12

## Objects

### uilogging.core.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/core/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Enum", 
    "absolute_import", 
    "convertEnum", 
    "getClientBuildVersion", 
    "getClientVersion", 
    "grouper", 
    "typing", 
    "zip_longest"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.common.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.common.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.common.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.common.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.common.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.common.convertEnum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.common.getClientBuildVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### uilogging.core.common.getClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (force=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### uilogging.core.common.grouper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iterable, batch)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.common.zip_longest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.common.zip_longest.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.common.zip_longest"
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- uilogging.core.common.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.common.Enum - **DECLARES_METHOD** -> uilogging.core.common.Enum._member_type_ (Runtime class dictionary)
- uilogging.core.common.Enum - **DECLARES_METHOD** -> uilogging.core.common.Enum._convert (Runtime class dictionary)
- uilogging.core.common.zip_longest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.common.zip_longest - **DECLARES_METHOD** -> uilogging.core.common.zip_longest.next (Runtime class dictionary)
- uilogging.core.common - **IMPORTS** -> typing (Runtime module namespace reference)