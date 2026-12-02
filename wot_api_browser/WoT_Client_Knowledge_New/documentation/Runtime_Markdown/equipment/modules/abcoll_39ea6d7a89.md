# _abcoll

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/_abcoll
- **Objects:** 53
- **Updated:** 2026-12-02 10:57:12

## Objects

### _abcoll

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/_abcoll.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ABCMeta", 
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
    "Sequence", 
    "Set", 
    "Sized", 
    "ValuesView", 
    "_hasattr", 
    "abstractmethod", 
    "sys"
  ]
}

### _abcoll.ABCMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### _abcoll.ABCMeta._dump_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.ABCMeta"
}

**Additional Topics:** Platform and System Integration

### _abcoll.ABCMeta.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subclass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.ABCMeta"
}

### _abcoll.Callable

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

### _abcoll.Container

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

### _abcoll.Hashable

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

### _abcoll.ItemsView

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

### _abcoll.ItemsView._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.ItemsView"
}

**Additional Topics:** User Interface

### _abcoll.Iterable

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

### _abcoll.Iterator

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

### _abcoll.Iterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Iterator"
}

### _abcoll.KeysView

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

### _abcoll.KeysView._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.KeysView"
}

**Additional Topics:** User Interface

### _abcoll.Mapping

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

### _abcoll.Mapping.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.MappingView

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

### _abcoll.MutableMapping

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

### _abcoll.MutableMapping.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableMapping.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableMapping.popitem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableMapping.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableMapping.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableSequence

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

### _abcoll.MutableSequence.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.insert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.reverse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSet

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

### _abcoll.MutableSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.MutableSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.MutableSet.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.MutableSet.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.MutableSet.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.Sequence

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

### _abcoll.Sequence.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Sequence"
}

### _abcoll.Sequence.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Sequence"
}

### _abcoll.Set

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

### _abcoll.Set._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Set"
}

### _abcoll.Set._hash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Set"
}

### _abcoll.Set.isdisjoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_abcoll.Set"
}

### _abcoll.Sized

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

### _abcoll.ValuesView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "_abcoll.MappingView"
  ]
}

**Additional Topics:** User Interface

### _abcoll._hasattr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (C, attr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### _abcoll.abstractmethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (funcobj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- _abcoll.Hashable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _abcoll.Container - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _abcoll.MutableSequence - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- _abcoll.MutableSequence - **DECLARES_METHOD** -> _abcoll.MutableSequence.insert (Runtime class dictionary)
- _abcoll.MutableSequence - **DECLARES_METHOD** -> _abcoll.MutableSequence.reverse (Runtime class dictionary)
- _abcoll.MutableSequence - **DECLARES_METHOD** -> _abcoll.MutableSequence.extend (Runtime class dictionary)
- _abcoll.MutableSequence - **DECLARES_METHOD** -> _abcoll.MutableSequence.remove (Runtime class dictionary)
- _abcoll.MutableSequence - **DECLARES_METHOD** -> _abcoll.MutableSequence.pop (Runtime class dictionary)
- _abcoll.MutableSequence - **DECLARES_METHOD** -> _abcoll.MutableSequence.append (Runtime class dictionary)
- _abcoll - **IMPORTS** -> sys (Runtime module namespace reference)
- _abcoll.KeysView - **INHERITS** -> _abcoll.MappingView (Runtime class __bases__)
- _abcoll.KeysView - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- _abcoll.KeysView - **DECLARES_METHOD** -> _abcoll.KeysView._from_iterable (Runtime class dictionary)
- _abcoll.MutableSet - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- _abcoll.MutableSet - **DECLARES_METHOD** -> _abcoll.MutableSet.clear (Runtime class dictionary)
- _abcoll.MutableSet - **DECLARES_METHOD** -> _abcoll.MutableSet.pop (Runtime class dictionary)
- _abcoll.MutableSet - **DECLARES_METHOD** -> _abcoll.MutableSet.add (Runtime class dictionary)
- _abcoll.MutableSet - **DECLARES_METHOD** -> _abcoll.MutableSet.remove (Runtime class dictionary)
- _abcoll.MutableSet - **DECLARES_METHOD** -> _abcoll.MutableSet.discard (Runtime class dictionary)
- _abcoll.Sized - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _abcoll.Set - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- _abcoll.Set - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- _abcoll.Set - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- _abcoll.Set - **DECLARES_METHOD** -> _abcoll.Set._from_iterable (Runtime class dictionary)
- _abcoll.Set - **DECLARES_METHOD** -> _abcoll.Set.isdisjoint (Runtime class dictionary)
- _abcoll.Set - **DECLARES_METHOD** -> _abcoll.Set._hash (Runtime class dictionary)
- _abcoll.Iterator - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- _abcoll.Iterator - **DECLARES_METHOD** -> _abcoll.Iterator.next (Runtime class dictionary)
- _abcoll.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- _abcoll.Sequence - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- _abcoll.Sequence - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- _abcoll.Sequence - **DECLARES_METHOD** -> _abcoll.Sequence.count (Runtime class dictionary)
- _abcoll.Sequence - **DECLARES_METHOD** -> _abcoll.Sequence.index (Runtime class dictionary)
- _abcoll.ValuesView - **INHERITS** -> _abcoll.MappingView (Runtime class __bases__)
- _abcoll.Mapping - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- _abcoll.Mapping - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- _abcoll.Mapping - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- _abcoll.Mapping - **DECLARES_METHOD** -> _abcoll.Mapping.get (Runtime class dictionary)
- _abcoll.Mapping - **DECLARES_METHOD** -> _abcoll.Mapping.keys (Runtime class dictionary)
- _abcoll.Mapping - **DECLARES_METHOD** -> _abcoll.Mapping.items (Runtime class dictionary)
- _abcoll.Mapping - **DECLARES_METHOD** -> _abcoll.Mapping.values (Runtime class dictionary)
- _abcoll.Mapping - **DECLARES_METHOD** -> _abcoll.Mapping.itervalues (Runtime class dictionary)
- _abcoll.Mapping - **DECLARES_METHOD** -> _abcoll.Mapping.iteritems (Runtime class dictionary)
- _abcoll.Mapping - **DECLARES_METHOD** -> _abcoll.Mapping.iterkeys (Runtime class dictionary)
- _abcoll.ABCMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- _abcoll.ABCMeta - **DECLARES_METHOD** -> _abcoll.ABCMeta._dump_registry (Runtime class dictionary)
- _abcoll.ABCMeta - **DECLARES_METHOD** -> _abcoll.ABCMeta.register (Runtime class dictionary)
- _abcoll.Iterable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _abcoll.ItemsView - **INHERITS** -> _abcoll.MappingView (Runtime class __bases__)
- _abcoll.ItemsView - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- _abcoll.ItemsView - **DECLARES_METHOD** -> _abcoll.ItemsView._from_iterable (Runtime class dictionary)
- _abcoll.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _abcoll.MutableMapping - **INHERITS** -> _abcoll.Mapping (Runtime class __bases__)
- _abcoll.MutableMapping - **DECLARES_METHOD** -> _abcoll.MutableMapping.setdefault (Runtime class dictionary)
- _abcoll.MutableMapping - **DECLARES_METHOD** -> _abcoll.MutableMapping.clear (Runtime class dictionary)
- _abcoll.MutableMapping - **DECLARES_METHOD** -> _abcoll.MutableMapping.update (Runtime class dictionary)
- _abcoll.MutableMapping - **DECLARES_METHOD** -> _abcoll.MutableMapping.pop (Runtime class dictionary)
- _abcoll.MutableMapping - **DECLARES_METHOD** -> _abcoll.MutableMapping.popitem (Runtime class dictionary)
- _abcoll.MappingView - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)