# future.builtins.iterators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.builtins.iterators
- **Objects:** 14
- **Updated:** 2026-12-02 10:59:58

## Objects

### future.builtins.iterators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/builtins/iterators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "absolute_import", 
    "division", 
    "filter", 
    "itertools", 
    "map", 
    "print_function", 
    "range", 
    "utils", 
    "zip"
  ]
}

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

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

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.iterators.filter"
}

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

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

**Additional Topics:** Maps and Environment, Python API and Object Model

### future.builtins.iterators.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.iterators.map"
}

**Additional Topics:** Maps and Environment, Python API and Object Model

### future.builtins.iterators.range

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

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.iterators.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.iterators.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.iterators.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.iterators.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.iterators.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.iterators.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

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

**Additional Topics:** Python API and Object Model

### future.builtins.iterators.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.iterators.zip"
}

**Additional Topics:** Python API and Object Model

## Relationships

- future.builtins.iterators.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.builtins.iterators.zip - **DECLARES_METHOD** -> future.builtins.iterators.zip.next (Runtime class dictionary)
- future.builtins.iterators.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.builtins.iterators.map - **DECLARES_METHOD** -> future.builtins.iterators.map.next (Runtime class dictionary)
- future.builtins.iterators.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- future.builtins.iterators.range - **DECLARES_METHOD** -> future.builtins.iterators.range.count (Runtime class dictionary)
- future.builtins.iterators.range - **DECLARES_METHOD** -> future.builtins.iterators.range.index (Runtime class dictionary)
- future.builtins.iterators.range - **DECLARES_PROPERTY** -> future.builtins.iterators.range.stop (Runtime property descriptor)
- future.builtins.iterators.range - **DECLARES_PROPERTY** -> future.builtins.iterators.range.start (Runtime property descriptor)
- future.builtins.iterators.range - **DECLARES_PROPERTY** -> future.builtins.iterators.range.step (Runtime property descriptor)
- future.builtins.iterators.range - **DECLARES_METHOD** -> future.builtins.iterators.range._newrange__getitem_slice (Runtime class dictionary)
- future.builtins.iterators.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.builtins.iterators.filter - **DECLARES_METHOD** -> future.builtins.iterators.filter.next (Runtime class dictionary)
- future.builtins.iterators - **IMPORTS** -> itertools (Runtime module namespace reference)
- future.builtins.iterators - **IMPORTS** -> future.utils (Runtime module namespace reference)