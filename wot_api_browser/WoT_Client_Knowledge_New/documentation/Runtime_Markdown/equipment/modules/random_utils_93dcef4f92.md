# random_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/random_utils
- **Objects:** 9
- **Updated:** 2026-12-02 11:22:32

## Objects

### random_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/random_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "absolute_import", 
    "bisect", 
    "deepcopy", 
    "division", 
    "getValueWithDeviationInPercent", 
    "itertools", 
    "random", 
    "typing", 
    "wchoices", 
    "weighted_choice", 
    "xrange"
  ]
}

### random_utils.bisect

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

bisect(a, x[, lo[, hi]]) -> index
bisect_right(a, x[, lo[, hi]]) -> index

Return the index where to insert item x in list a, assuming a is sorted.

The return value i is such that all e in a[:i] have e <= x, and all e in
a[i:] have e > x.  So if x already appears in the list, i points just
beyond the rightmost x already there

Optional args lo (default 0) and hi (default len(a)) bound the
slice of a to be searched.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### random_utils.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### random_utils.getValueWithDeviationInPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, deviation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### random_utils.wchoices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ncounts", 
    "nseq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### random_utils.wchoices.ncounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "random_utils.wchoices"
}

### random_utils.wchoices.nseq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "random_utils.wchoices"
}

### random_utils.weighted_choice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### random_utils.xrange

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

- random_utils.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- random_utils - **IMPORTS** -> random (Runtime module namespace reference)
- random_utils.wchoices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- random_utils.wchoices - **DECLARES_METHOD** -> random_utils.wchoices.ncounts (Runtime class dictionary)
- random_utils.wchoices - **DECLARES_METHOD** -> random_utils.wchoices.nseq (Runtime class dictionary)
- random_utils - **IMPORTS** -> itertools (Runtime module namespace reference)
- random_utils - **IMPORTS** -> typing (Runtime module namespace reference)