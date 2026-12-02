# future.types.newdict

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.types.newdict
- **Objects:** 28
- **Updated:** 2026-12-02 11:00:01

## Objects

### future.types.newdict

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/types/newdict.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseNewDict", 
    "_builtin_dict", 
    "newdict", 
    "newobject", 
    "sys", 
    "ver", 
    "with_metaclass"
  ]
}

### future.types.newdict.BaseNewDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### future.types.newdict._builtin_dict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

dict() -> new empty dictionary
dict(mapping) -> new dictionary initialized from a mapping object's
    (key, value) pairs
dict(iterable) -> new dictionary initialized as if via:
    d = {}
    for k, v in iterable:
        d[k] = v
dict(**kwargs) -> new dictionary initialized with the name=value pairs
    in the keyword argument list.  For example:  dict(one=1, two=2)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newdict._builtin_dict.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.clear() -> None.  Remove all items from D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dict.fromkeys(S[,v]) -> New dict with keys from S and values equal to v.
v defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.get(k[,d]) -> D[k] if k in D, else d.  d defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.has_key(k) -> True if D has a key k, else False

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.items() -> list of D's (key, value) pairs, as 2-tuples

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iteritems() -> an iterator over the (key, value) items of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iterkeys() -> an iterator over the keys of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.itervalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.itervalues() -> an iterator over the values of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.keys() -> list of D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.pop(k[,d]) -> v, remove specified key and return the corresponding value.
If key is not found, d is returned if given, otherwise KeyError is raised

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.popitem() -> (k, v), remove and return some (key, value) pair as a
2-tuple; but raise KeyError if D is empty.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.setdefault(k[,d]) -> D.get(k,d), also set D[k]=d if k not in D

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.update([E, ]**F) -> None.  Update D from dict/iterable E and F.
If E present and has a .keys() method, does:     for k in E: D[k] = E[k]
If E present and lacks .keys() method, does:     for (k, v) in E: D[k] = v
In either case, this is followed by: for k in F: D[k] = F[k]

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.values() -> list of D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

### future.types.newdict._builtin_dict.viewitems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewitems() -> a set-like object providing a view on D's items

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

**Additional Topics:** User Interface

### future.types.newdict._builtin_dict.viewkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewkeys() -> a set-like object providing a view on D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

**Additional Topics:** User Interface

### future.types.newdict._builtin_dict.viewvalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewvalues() -> an object providing a view on D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict._builtin_dict"
}

**Additional Topics:** User Interface

### future.types.newdict.newdict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "items", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### future.types.newdict.newdict.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewitems() -> a set-like object providing a view on D's items

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict.newdict"
}

**Additional Topics:** User Interface

### future.types.newdict.newdict.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewkeys() -> a set-like object providing a view on D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict.newdict"
}

**Additional Topics:** User Interface

### future.types.newdict.newdict.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewvalues() -> an object providing a view on D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict.newdict"
}

**Additional Topics:** User Interface

### future.types.newdict.newobject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newdict.newobject.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newdict.newobject"
}

### future.types.newdict.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- future.types.newdict.newdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- future.types.newdict.newdict - **DECLARES_METHOD** -> future.types.newdict.newdict.values (Runtime class dictionary)
- future.types.newdict.newdict - **DECLARES_METHOD** -> future.types.newdict.newdict.keys (Runtime class dictionary)
- future.types.newdict.newdict - **DECLARES_METHOD** -> future.types.newdict.newdict.items (Runtime class dictionary)
- future.types.newdict._builtin_dict - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.get (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.keys (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.update (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.pop (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.has_key (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.viewkeys (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.popitem (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.copy (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.setdefault (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.viewitems (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.fromkeys (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.items (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.clear (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.viewvalues (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.values (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.itervalues (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.iterkeys (Runtime class dictionary)
- future.types.newdict._builtin_dict - **DECLARES_METHOD** -> future.types.newdict._builtin_dict.iteritems (Runtime class dictionary)
- future.types.newdict - **IMPORTS** -> sys (Runtime module namespace reference)
- future.types.newdict.newobject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newdict.newobject - **DECLARES_METHOD** -> future.types.newdict.newobject.next (Runtime class dictionary)
- future.types.newdict.BaseNewDict - **INHERITS** -> __builtin__.type (Runtime class __bases__)