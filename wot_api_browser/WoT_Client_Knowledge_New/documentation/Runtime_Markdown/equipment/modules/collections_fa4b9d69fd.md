# collections

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/collections
- **Objects:** 101
- **Updated:** 2026-12-02 10:57:59

## Objects

### collections

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/collections.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "Callable", 
    "Container", 
    "Counter", 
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
    "OrderedDict", 
    "Sequence", 
    "Set", 
    "Sized", 
    "ValuesView", 
    "_abcoll", 
    "_chain", 
    "_class_template", 
    "_eq", 
    "_field_template", 
    "_get_ident", 
    "_heapq", 
    "_imap", 
    "_iskeyword", 
    "_itemgetter", 
    "_repeat", 
    "_repr_template", 
    "_starmap", 
    "_sys", 
    "defaultdict", 
    "deque", 
    "namedtuple"
  ]
}

### collections.Callable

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

### collections.Container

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

### collections.Counter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Statistics and Analytics

### collections.Counter.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Counter"
}

**Additional Topics:** Statistics and Analytics

### collections.Counter.elements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Counter"
}

**Additional Topics:** Statistics and Analytics

### collections.Counter.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Counter"
}

**Additional Topics:** Statistics and Analytics

### collections.Counter.most_common

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Counter"
}

**Additional Topics:** Statistics and Analytics

### collections.Counter.subtract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Counter"
}

**Additional Topics:** Statistics and Analytics

### collections.Counter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Counter"
}

**Additional Topics:** Statistics and Analytics

### collections.Hashable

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

### collections.ItemsView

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

### collections.ItemsView._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.ItemsView"
}

**Additional Topics:** User Interface

### collections.Iterable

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

### collections.Iterator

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

### collections.Iterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Iterator"
}

### collections.KeysView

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

### collections.KeysView._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.KeysView"
}

**Additional Topics:** User Interface

### collections.Mapping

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

### collections.Mapping.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Mapping"
}

### collections.MappingView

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

### collections.MutableMapping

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

### collections.MutableMapping.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableMapping.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableMapping.popitem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableMapping.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableMapping.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableSequence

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

### collections.MutableSequence.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.insert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.reverse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSet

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

### collections.MutableSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSet"
}

### collections.MutableSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSet"
}

### collections.MutableSet.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSet"
}

### collections.MutableSet.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSet"
}

### collections.MutableSet.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.MutableSet"
}

### collections.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### collections.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.OrderedDict"
}

### collections.Sequence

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

### collections.Sequence.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Sequence"
}

### collections.Sequence.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Sequence"
}

### collections.Set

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

### collections.Set._from_iterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, it)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Set"
}

### collections.Set._hash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Set"
}

### collections.Set.isdisjoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.Set"
}

### collections.Sized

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

### collections.ValuesView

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

### collections._chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### collections._chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections._chain"
}

### collections._chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections._chain"
}

### collections._class_template

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

class {typename}(tuple):
    '{typename}({arg_list})'

    __slots__ = ()

    _fields = {field_names!r}

    def __new__(_cls, {arg_list}):
        'Create new instance of {typename}({arg_list})'
   

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### collections._eq

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

eq(a, b) -- Same as a==b.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### collections._field_template

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

    {name} = _property(_itemgetter({index:d}), doc='Alias for field number {index:d}')


**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### collections._get_ident

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

get_ident() -> integer

Return a non-zero integer that uniquely identifies the current thread
amongst other threads that exist simultaneously.
This may be used to identify per-thread resources.
Even though on some platforms threads identities may appear to be
allocated consecutive numbers starting at 1, this behavior should not
be relied upon, and the number should be seen purely as a magic cookie.
A thread's identity may be reused for another thread after it exits.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, BigWorld Engine, Entities and Components, Platform and System Integration

### collections._imap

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

**Additional Topics:** Maps and Environment

### collections._imap.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections._imap"
}

### collections._iskeyword

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

x.__contains__(y) <==> y in x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### collections._itemgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### collections._repeat

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

repeat(object [,times]) -> create an iterator which returns the object
for the specified number of times.  If not specified, returns the object
endlessly.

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

### collections._repeat.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections._repeat"
}

### collections._repr_template

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{name}=%r

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### collections._starmap

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

starmap(function, sequence) --> starmap object

Return an iterator whose values are returned from the function evaluated
with an argument tuple taken from the given sequence.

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

### collections._starmap.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections._starmap"
}

### collections.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### collections.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.defaultdict"
}

### collections.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### collections.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections.deque"
}

### collections.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- collections.Hashable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections.deque - **DECLARES_METHOD** -> collections.deque.extend (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.appendleft (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.popleft (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.pop (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.remove (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.append (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.reverse (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.count (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.rotate (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.clear (Runtime class dictionary)
- collections.deque - **DECLARES_METHOD** -> collections.deque.extendleft (Runtime class dictionary)
- collections.Container - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections.ValuesView - **INHERITS** -> _abcoll.MappingView (Runtime class __bases__)
- collections.Counter - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- collections.Counter - **DECLARES_METHOD** -> collections.Counter.elements (Runtime class dictionary)
- collections.Counter - **DECLARES_METHOD** -> collections.Counter.update (Runtime class dictionary)
- collections.Counter - **DECLARES_METHOD** -> collections.Counter.most_common (Runtime class dictionary)
- collections.Counter - **DECLARES_METHOD** -> collections.Counter.copy (Runtime class dictionary)
- collections.Counter - **DECLARES_METHOD** -> collections.Counter.subtract (Runtime class dictionary)
- collections.Counter - **DECLARES_METHOD** -> collections.Counter.fromkeys (Runtime class dictionary)
- collections.MutableSequence - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- collections.MutableSequence - **DECLARES_METHOD** -> collections.MutableSequence.insert (Runtime class dictionary)
- collections.MutableSequence - **DECLARES_METHOD** -> collections.MutableSequence.reverse (Runtime class dictionary)
- collections.MutableSequence - **DECLARES_METHOD** -> collections.MutableSequence.extend (Runtime class dictionary)
- collections.MutableSequence - **DECLARES_METHOD** -> collections.MutableSequence.remove (Runtime class dictionary)
- collections.MutableSequence - **DECLARES_METHOD** -> collections.MutableSequence.pop (Runtime class dictionary)
- collections.MutableSequence - **DECLARES_METHOD** -> collections.MutableSequence.append (Runtime class dictionary)
- collections.Sized - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections._imap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections._imap - **DECLARES_METHOD** -> collections._imap.next (Runtime class dictionary)
- collections.KeysView - **INHERITS** -> _abcoll.MappingView (Runtime class __bases__)
- collections.KeysView - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- collections.KeysView - **DECLARES_METHOD** -> collections.KeysView._from_iterable (Runtime class dictionary)
- collections.MutableSet - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- collections.MutableSet - **DECLARES_METHOD** -> collections.MutableSet.clear (Runtime class dictionary)
- collections.MutableSet - **DECLARES_METHOD** -> collections.MutableSet.pop (Runtime class dictionary)
- collections.MutableSet - **DECLARES_METHOD** -> collections.MutableSet.add (Runtime class dictionary)
- collections.MutableSet - **DECLARES_METHOD** -> collections.MutableSet.remove (Runtime class dictionary)
- collections.MutableSet - **DECLARES_METHOD** -> collections.MutableSet.discard (Runtime class dictionary)
- collections - **IMPORTS** -> sys (Runtime module namespace reference)
- collections - **IMPORTS** -> heapq (Runtime module namespace reference)
- collections.Set - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- collections.Set - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- collections.Set - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- collections.Set - **DECLARES_METHOD** -> collections.Set._from_iterable (Runtime class dictionary)
- collections.Set - **DECLARES_METHOD** -> collections.Set.isdisjoint (Runtime class dictionary)
- collections.Set - **DECLARES_METHOD** -> collections.Set._hash (Runtime class dictionary)
- collections.Iterator - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- collections.Iterator - **DECLARES_METHOD** -> collections.Iterator.next (Runtime class dictionary)
- collections.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- collections.Sequence - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- collections.Sequence - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- collections.Sequence - **DECLARES_METHOD** -> collections.Sequence.count (Runtime class dictionary)
- collections.Sequence - **DECLARES_METHOD** -> collections.Sequence.index (Runtime class dictionary)
- collections._chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections._chain - **DECLARES_METHOD** -> collections._chain.from_iterable (Runtime class dictionary)
- collections._chain - **DECLARES_METHOD** -> collections._chain.next (Runtime class dictionary)
- collections.Mapping - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- collections.Mapping - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- collections.Mapping - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- collections.Mapping - **DECLARES_METHOD** -> collections.Mapping.get (Runtime class dictionary)
- collections.Mapping - **DECLARES_METHOD** -> collections.Mapping.keys (Runtime class dictionary)
- collections.Mapping - **DECLARES_METHOD** -> collections.Mapping.items (Runtime class dictionary)
- collections.Mapping - **DECLARES_METHOD** -> collections.Mapping.values (Runtime class dictionary)
- collections.Mapping - **DECLARES_METHOD** -> collections.Mapping.itervalues (Runtime class dictionary)
- collections.Mapping - **DECLARES_METHOD** -> collections.Mapping.iteritems (Runtime class dictionary)
- collections.Mapping - **DECLARES_METHOD** -> collections.Mapping.iterkeys (Runtime class dictionary)
- collections.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections._repeat - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections._repeat - **DECLARES_METHOD** -> collections._repeat.next (Runtime class dictionary)
- collections - **IMPORTS** -> _abcoll (Runtime module namespace reference)
- collections._itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections.Iterable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections.ItemsView - **INHERITS** -> _abcoll.MappingView (Runtime class __bases__)
- collections.ItemsView - **INHERITS** -> _abcoll.Set (Runtime class __bases__)
- collections.ItemsView - **DECLARES_METHOD** -> collections.ItemsView._from_iterable (Runtime class dictionary)
- collections.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- collections.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.keys (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.iteritems (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.update (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.pop (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.move_to_end (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.popitem (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.copy (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.iterkeys (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.fromkeys (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.setdefault (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.items (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.clear (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.values (Runtime class dictionary)
- collections.OrderedDict - **DECLARES_METHOD** -> collections.OrderedDict.itervalues (Runtime class dictionary)
- collections.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- collections.defaultdict - **DECLARES_METHOD** -> collections.defaultdict.copy (Runtime class dictionary)
- collections.MutableMapping - **INHERITS** -> _abcoll.Mapping (Runtime class __bases__)
- collections.MutableMapping - **DECLARES_METHOD** -> collections.MutableMapping.setdefault (Runtime class dictionary)
- collections.MutableMapping - **DECLARES_METHOD** -> collections.MutableMapping.clear (Runtime class dictionary)
- collections.MutableMapping - **DECLARES_METHOD** -> collections.MutableMapping.update (Runtime class dictionary)
- collections.MutableMapping - **DECLARES_METHOD** -> collections.MutableMapping.pop (Runtime class dictionary)
- collections.MutableMapping - **DECLARES_METHOD** -> collections.MutableMapping.popitem (Runtime class dictionary)
- collections.MappingView - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- collections._starmap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- collections._starmap - **DECLARES_METHOD** -> collections._starmap.next (Runtime class dictionary)