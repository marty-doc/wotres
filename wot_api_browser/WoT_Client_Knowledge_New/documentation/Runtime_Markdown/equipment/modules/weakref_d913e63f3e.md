# weakref

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/weakref
- **Objects:** 66
- **Updated:** 2026-12-02 11:23:38

## Objects

### weakref

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/weakref.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CallableProxyType", 
    "KeyedRef", 
    "ProxyType", 
    "ProxyTypes", 
    "ReferenceError", 
    "ReferenceType", 
    "UserDict", 
    "WeakKeyDictionary", 
    "WeakSet", 
    "WeakValueDictionary", 
    "_IterationGuard", 
    "_remove_dead_weakref", 
    "getweakrefcount", 
    "getweakrefs", 
    "proxy", 
    "ref"
  ]
}

### weakref.CallableProxyType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### weakref.CallableProxyType.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.CallableProxyType"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### weakref.KeyedRef

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "key"
  ], 
  "bases": [
    "__builtin__.weakref"
  ]
}

### weakref.ProxyType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### weakref.ProxyType.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.ProxyType"
}

### weakref.ReferenceError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Weak ref proxy used after referent went away.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### weakref.ReferenceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### weakref.WeakKeyDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_commit_removals", 
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeyrefs", 
    "iterkeys", 
    "itervalues", 
    "keyrefs", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update"
  ], 
  "bases": [
    "UserDict.UserDict"
  ]
}

### weakref.WeakKeyDictionary._commit_removals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.has_key

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.iterkeyrefs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.keyrefs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.popitem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakKeyDictionary.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakKeyDictionary"
}

### weakref.WeakSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_commit_removals", 
    "add", 
    "clear", 
    "copy", 
    "difference", 
    "difference_update", 
    "discard", 
    "intersection", 
    "intersection_update", 
    "isdisjoint", 
    "issubset", 
    "issuperset", 
    "pop", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### weakref.WeakSet._commit_removals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.difference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.difference_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.intersection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### weakref.WeakSet.intersection_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### weakref.WeakSet.isdisjoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.issubset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.issuperset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.symmetric_difference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

**Additional Topics:** Statistics and Analytics

### weakref.WeakSet.symmetric_difference_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

**Additional Topics:** Statistics and Analytics

### weakref.WeakSet.union

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakSet.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakSet"
}

### weakref.WeakValueDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_commit_removals", 
    "clear", 
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervaluerefs", 
    "itervalues", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "valuerefs", 
    "values"
  ], 
  "bases": [
    "UserDict.UserDict"
  ]
}

### weakref.WeakValueDictionary._commit_removals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.has_key

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.itervaluerefs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.popitem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.valuerefs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref.WeakValueDictionary.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "weakref.WeakValueDictionary"
}

### weakref._IterationGuard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### weakref._remove_dead_weakref

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

_remove_dead_weakref(dict, key) -- atomically remove key from dict
if it points to a dead weakref.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### weakref.getweakrefcount

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getweakrefcount(object) -- return the number of weak references
to 'object'.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### weakref.getweakrefs

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getweakrefs(object) -- return a list of all weak reference objects
that point to 'object'.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### weakref.proxy

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

proxy(object[, callback]) -- create a proxy object that weakly
references 'object'.  'callback', if given, is called with a
reference to the proxy when 'object' is about to be finalized.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### weakref.ref

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- weakref.CallableProxyType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- weakref.CallableProxyType - **DECLARES_METHOD** -> weakref.CallableProxyType.next (Runtime class dictionary)
- weakref.WeakKeyDictionary - **INHERITS** -> UserDict.UserDict (Runtime class __bases__)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.get (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.keys (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.iteritems (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.update (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.pop (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.has_key (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.keyrefs (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.popitem (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.copy (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.iterkeys (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary._commit_removals (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.setdefault (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.items (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.iterkeyrefs (Runtime class dictionary)
- weakref.WeakKeyDictionary - **DECLARES_METHOD** -> weakref.WeakKeyDictionary.itervalues (Runtime class dictionary)
- weakref.ProxyType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- weakref.ProxyType - **DECLARES_METHOD** -> weakref.ProxyType.next (Runtime class dictionary)
- weakref - **IMPORTS** -> UserDict (Runtime module namespace reference)
- weakref._IterationGuard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- weakref.KeyedRef - **INHERITS** -> __builtin__.weakref (Runtime class __bases__)
- weakref.ReferenceError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- weakref.WeakValueDictionary - **INHERITS** -> UserDict.UserDict (Runtime class __bases__)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.get (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.iteritems (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.valuerefs (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.update (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.itervaluerefs (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.has_key (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.pop (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.popitem (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.copy (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.iterkeys (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary._commit_removals (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.setdefault (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.items (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.clear (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.values (Runtime class dictionary)
- weakref.WeakValueDictionary - **DECLARES_METHOD** -> weakref.WeakValueDictionary.itervalues (Runtime class dictionary)
- weakref.ReferenceType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- weakref.ref - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- weakref.WeakSet - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.issubset (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.symmetric_difference (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.pop (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.issuperset (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.intersection_update (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet._commit_removals (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.intersection (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.difference (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.difference_update (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.union (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.add (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.symmetric_difference_update (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.update (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.copy (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.isdisjoint (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.clear (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.remove (Runtime class dictionary)
- weakref.WeakSet - **DECLARES_METHOD** -> weakref.WeakSet.discard (Runtime class dictionary)