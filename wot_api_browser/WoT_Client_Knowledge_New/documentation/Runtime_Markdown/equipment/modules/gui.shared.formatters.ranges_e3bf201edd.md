# gui.shared.formatters.ranges

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.formatters.ranges
- **Objects:** 15
- **Updated:** 2026-12-02 11:16:28

## Objects

### gui.shared.formatters.ranges

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/formatters/ranges.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "absolute_import", 
    "int2roman", 
    "lmap", 
    "numberRanges", 
    "range", 
    "romanStringRanges", 
    "stringRanges", 
    "toRangeString", 
    "toRomanRangeString"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Maps and Environment

### gui.shared.formatters.ranges.numberRanges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence, step)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ranges.range"
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ranges.range"
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.ranges.range"
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ranges.range"
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ranges.range"
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.formatters.ranges.range"
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.romanStringRanges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence, step)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.stringRanges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence, step)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.toRangeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.ranges.toRomanRangeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.formatters.ranges.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.formatters.ranges.range - **DECLARES_METHOD** -> gui.shared.formatters.ranges.range.count (Runtime class dictionary)
- gui.shared.formatters.ranges.range - **DECLARES_METHOD** -> gui.shared.formatters.ranges.range.index (Runtime class dictionary)
- gui.shared.formatters.ranges.range - **DECLARES_PROPERTY** -> gui.shared.formatters.ranges.range.stop (Runtime property descriptor)
- gui.shared.formatters.ranges.range - **DECLARES_PROPERTY** -> gui.shared.formatters.ranges.range.start (Runtime property descriptor)
- gui.shared.formatters.ranges.range - **DECLARES_PROPERTY** -> gui.shared.formatters.ranges.range.step (Runtime property descriptor)
- gui.shared.formatters.ranges.range - **DECLARES_METHOD** -> gui.shared.formatters.ranges.range._newrange__getitem_slice (Runtime class dictionary)