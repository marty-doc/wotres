# py2to3.moves.collections.abc

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/py2to3.moves.collections.abc
- **Objects:** 48
- **Updated:** 2026-12-02 11:22:31

## Objects

### py2to3.moves.collections.abc

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/py2to3/moves/collections/abc.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "Callable", 
    "Container", 
    "Hashable", 
    "ItemsView", 
    "Iterable", 
    "Iterator", 
    "KeysView", 
    "Mapping", 
    "MappingView", 
    "MutableMapping", 
    "MutableSequence", 
    "MutableSet", 
    "PY3", 
    "Sequence", 
    "Set", 
    "Sized", 
    "absolute_import"
  ]
}

### py2to3.moves.collections.abc.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### py2to3.moves.collections.abc.Container

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### py2to3.moves.collections.abc.Hashable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### py2to3.moves.collections.abc.ItemsView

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
    "_from_iterable"
  ], 
  "bases": [
    "_abcoll.MappingView", 
    "_abcoll.Set"
  ]
}

**Additional Topics:** User Interface

### py2to3.moves.collections.abc.ItemsView._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.ItemsView"
}

**Additional Topics:** User Interface

### py2to3.moves.collections.abc.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### py2to3.moves.collections.abc.Iterator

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

### py2to3.moves.collections.abc.Iterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Iterator"
}

### py2to3.moves.collections.abc.KeysView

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
    "_from_iterable"
  ], 
  "bases": [
    "_abcoll.MappingView", 
    "_abcoll.Set"
  ]
}

**Additional Topics:** User Interface

### py2to3.moves.collections.abc.KeysView._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.KeysView"
}

**Additional Topics:** User Interface

### py2to3.moves.collections.abc.Mapping

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### py2to3.moves.collections.abc.Mapping.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.MappingView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "_abcoll.Sized"
  ]
}

**Additional Topics:** User Interface

### py2to3.moves.collections.abc.MutableMapping

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_MutableMapping__marker", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update"
  ], 
  "bases": [
    "_abcoll.Mapping"
  ]
}

### py2to3.moves.collections.abc.MutableMapping.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableMapping.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableMapping.popitem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableMapping.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableMapping.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableSequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "append", 
    "extend", 
    "insert", 
    "pop", 
    "remove", 
    "reverse"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### py2to3.moves.collections.abc.MutableSequence.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.insert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.reverse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "add", 
    "clear", 
    "discard", 
    "pop", 
    "remove"
  ], 
  "bases": [
    "_abcoll.Set"
  ]
}

### py2to3.moves.collections.abc.MutableSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.MutableSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.MutableSet.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.MutableSet.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.MutableSet.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### py2to3.moves.collections.abc.Sequence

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

### py2to3.moves.collections.abc.Sequence.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Sequence"
}

### py2to3.moves.collections.abc.Sequence.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Sequence"
}

### py2to3.moves.collections.abc.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_from_iterable", 
    "_hash", 
    "isdisjoint"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### py2to3.moves.collections.abc.Set._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Set"
}

### py2to3.moves.collections.abc.Set._hash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Set"
}

### py2to3.moves.collections.abc.Set.isdisjoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.collections.abc.Set"
}

### py2to3.moves.collections.abc.Sized

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- py2to3.moves.collections.abc.Hashable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.abc.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.abc.Set - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.abc.Set - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.abc.Set - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.abc.Set - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Set._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.abc.Set - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Set.isdisjoint (Runtime class dictionary)
- py2to3.moves.collections.abc.Set - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Set._hash (Runtime class dictionary)
- py2to3.moves.collections.abc.Container - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.abc.ItemsView - **INHERITS** -> _abcoll.MappingView (Runtime class __bases__)
- py2to3.moves.collections.abc.ItemsView - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.abc.ItemsView - **DECLARES_METHOD** -> py2to3.moves.collections.abc.ItemsView._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.abc.Iterator - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.abc.Iterator - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Iterator.next (Runtime class dictionary)
- py2to3.moves.collections.abc.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.abc.Sequence - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.abc.Sequence - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.abc.Sequence - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Sequence.count (Runtime class dictionary)
- py2to3.moves.collections.abc.Sequence - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Sequence.index (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.abc.Mapping - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.abc.Mapping - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.abc.Mapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Mapping.get (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Mapping.keys (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Mapping.items (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Mapping.values (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Mapping.itervalues (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Mapping.iteritems (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.Mapping.iterkeys (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.abc.MutableSet - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSet.clear (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSet.pop (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSet.add (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSet.remove (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSet.discard (Runtime class dictionary)
- py2to3.moves.collections.abc.Sized - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.abc.MutableSequence - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- py2to3.moves.collections.abc.MutableSequence - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSequence.insert (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSequence.reverse (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSequence.extend (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSequence.remove (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSequence.pop (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableSequence.append (Runtime class dictionary)
- py2to3.moves.collections.abc.MappingView - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.abc.KeysView - **INHERITS** -> _abcoll.MappingView (Runtime class __bases__)
- py2to3.moves.collections.abc.KeysView - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.abc.KeysView - **DECLARES_METHOD** -> py2to3.moves.collections.abc.KeysView._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping - **INHERITS** -> _abcoll.Mapping (Runtime class __bases__)
- py2to3.moves.collections.abc.MutableMapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableMapping.setdefault (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableMapping.clear (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableMapping.update (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableMapping.pop (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping - **DECLARES_METHOD** -> py2to3.moves.collections.abc.MutableMapping.popitem (Runtime class dictionary)
- py2to3.moves.collections.abc.Iterable - **INHERITS** -> __builtin__.object (Runtime class __bases__)