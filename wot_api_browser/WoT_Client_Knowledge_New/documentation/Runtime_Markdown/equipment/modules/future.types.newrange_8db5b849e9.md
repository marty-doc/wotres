# future.types.newrange

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.types.newrange
- **Objects:** 22
- **Updated:** 2026-12-02 11:00:02

## Objects

### future.types.newrange

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/types/newrange.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Iterator", 
    "PY2", 
    "Sequence", 
    "_count", 
    "absolute_import", 
    "count", 
    "islice", 
    "newrange", 
    "range_iterator"
  ]
}

### future.types.newrange.Iterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "next"
  ], 
  "bases": [
    "_abcoll.Iterable"
  ]
}

### future.types.newrange.Iterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.Iterator"
}

### future.types.newrange.PY2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### future.types.newrange.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "count", 
    "index"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### future.types.newrange.Sequence.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.Sequence"
}

### future.types.newrange.Sequence.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.Sequence"
}

### future.types.newrange._count

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

count(start=0, step=1) --> count object

Return a count object whose .next() method returns consecutive values.
Equivalent to:

    def count(firstval=0, step=1):
        x = firstval
        while 1:
            yield x
            x += step

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newrange._count.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange._count"
}

### future.types.newrange.count

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

count(start=0, step=1) --> count object

Return a count object whose .next() method returns consecutive values.
Equivalent to:

    def count(firstval=0, step=1):
        x = firstval
        while 1:
            yield x
            x += step

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newrange.count.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.count"
}

### future.types.newrange.islice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

islice(iterable, [start,] stop [, step]) --> islice object

Return an iterator whose next() method returns selected values from an
iterable.  If start is specified, will skip all preceding elements;
otherwise, start defaults to zero.  Step defaults to one.  If
specified as another value, step determines how many values are 
skipped between successive calls.  Works like a slice() on a list
but returns an iterator.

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

**Additional Topics:** Client-Server Communication

### future.types.newrange.islice.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.islice"
}

### future.types.newrange.newrange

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

### future.types.newrange.newrange._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.range_iterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "next"
  ], 
  "bases": [
    "_abcoll.Iterator"
  ]
}

### future.types.newrange.range_iterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newrange.range_iterator"
}

## Relationships

- future.types.newrange.count - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newrange.count - **DECLARES_METHOD** -> future.types.newrange.count.next (Runtime class dictionary)
- future.types.newrange._count - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newrange._count - **DECLARES_METHOD** -> future.types.newrange._count.next (Runtime class dictionary)
- future.types.newrange.Iterator - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- future.types.newrange.Iterator - **DECLARES_METHOD** -> future.types.newrange.Iterator.next (Runtime class dictionary)
- future.types.newrange.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- future.types.newrange.Sequence - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- future.types.newrange.Sequence - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- future.types.newrange.Sequence - **DECLARES_METHOD** -> future.types.newrange.Sequence.count (Runtime class dictionary)
- future.types.newrange.Sequence - **DECLARES_METHOD** -> future.types.newrange.Sequence.index (Runtime class dictionary)
- future.types.newrange.range_iterator - **INHERITS** -> _abcoll.Iterator (Runtime class __bases__)
- future.types.newrange.range_iterator - **DECLARES_METHOD** -> future.types.newrange.range_iterator.next (Runtime class dictionary)
- future.types.newrange.newrange - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- future.types.newrange.newrange - **DECLARES_METHOD** -> future.types.newrange.newrange.count (Runtime class dictionary)
- future.types.newrange.newrange - **DECLARES_METHOD** -> future.types.newrange.newrange.index (Runtime class dictionary)
- future.types.newrange.newrange - **DECLARES_PROPERTY** -> future.types.newrange.newrange.stop (Runtime property descriptor)
- future.types.newrange.newrange - **DECLARES_PROPERTY** -> future.types.newrange.newrange.start (Runtime property descriptor)
- future.types.newrange.newrange - **DECLARES_PROPERTY** -> future.types.newrange.newrange.step (Runtime property descriptor)
- future.types.newrange.newrange - **DECLARES_METHOD** -> future.types.newrange.newrange._newrange__getitem_slice (Runtime class dictionary)
- future.types.newrange.islice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newrange.islice - **DECLARES_METHOD** -> future.types.newrange.islice.next (Runtime class dictionary)