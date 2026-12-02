# intervals

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/intervals
- **Objects:** 9
- **Updated:** 2026-12-02 11:20:01

## Objects

### intervals

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/intervals.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Interval", 
    "_Interval", 
    "absolute_import", 
    "collections"
  ]
}

### intervals.Interval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EMPTY", 
    "_Interval__compare"
  ], 
  "bases": [
    "intervals.Interval"
  ]
}

### intervals.Interval._Interval__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "intervals.Interval"
}

### intervals._Interval

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Interval(begin, end)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "begin", 
    "end"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### intervals._Interval._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "intervals._Interval"
}

### intervals._Interval._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Interval object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "intervals._Interval"
}

### intervals._Interval._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Interval object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "intervals._Interval"
}

### intervals._Interval.begin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "intervals._Interval"
}

### intervals._Interval.end

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "intervals._Interval"
}

## Relationships

- intervals - **IMPORTS** -> collections (Runtime module namespace reference)
- intervals._Interval - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- intervals._Interval - **DECLARES_PROPERTY** -> intervals._Interval.end (Runtime property descriptor)
- intervals._Interval - **DECLARES_METHOD** -> intervals._Interval._make (Runtime class dictionary)
- intervals._Interval - **DECLARES_PROPERTY** -> intervals._Interval.begin (Runtime property descriptor)
- intervals._Interval - **DECLARES_METHOD** -> intervals._Interval._replace (Runtime class dictionary)
- intervals._Interval - **DECLARES_METHOD** -> intervals._Interval._asdict (Runtime class dictionary)
- intervals.Interval - **INHERITS** -> intervals.Interval (Runtime class __bases__)
- intervals.Interval - **DECLARES_METHOD** -> intervals.Interval._Interval__compare (Runtime class dictionary)