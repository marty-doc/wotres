# future.types.newlist

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.types.newlist
- **Objects:** 18
- **Updated:** 2026-12-02 11:00:02

## Objects

### future.types.newlist

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/types/newlist.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseNewList", 
    "_builtin_list", 
    "copy", 
    "newlist", 
    "newobject", 
    "sys", 
    "ver", 
    "with_metaclass"
  ]
}

### future.types.newlist.BaseNewList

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

### future.types.newlist._builtin_list

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

list() -> new empty list
list(iterable) -> new list initialized from iterable's items

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "append", 
    "count", 
    "extend", 
    "index", 
    "insert", 
    "pop", 
    "remove", 
    "reverse", 
    "sort"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newlist._builtin_list.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.append(object) -- append object to end

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist._builtin_list.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist._builtin_list.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.extend(iterable) -- extend list by appending elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist._builtin_list.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.index(value, [start, [stop]]) -> integer -- return first index of value.
Raises ValueError if the value is not present.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist._builtin_list.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.insert(index, object) -- insert object before index

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist._builtin_list.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.pop([index]) -> item -- remove and return item at index (default last).
Raises IndexError if list is empty or index is out of range.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist._builtin_list.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.remove(value) -- remove first occurrence of value.
Raises ValueError if the value is not present.

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist._builtin_list.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist._builtin_list.sort

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.sort(cmp=None, key=None, reverse=False) -- stable sort *IN PLACE*;
cmp(x, y) -> -1, 0, 1

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist._builtin_list"
}

### future.types.newlist.newlist

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "copy"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### future.types.newlist.newlist.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist.newlist"
}

### future.types.newlist.newlist.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist.newlist"
}

### future.types.newlist.newobject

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

### future.types.newlist.newobject.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.types.newlist.newobject"
}

### future.types.newlist.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- future.types.newlist.BaseNewList - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- future.types.newlist.newobject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newlist.newobject - **DECLARES_METHOD** -> future.types.newlist.newobject.next (Runtime class dictionary)
- future.types.newlist.newlist - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- future.types.newlist.newlist - **DECLARES_METHOD** -> future.types.newlist.newlist.clear (Runtime class dictionary)
- future.types.newlist.newlist - **DECLARES_METHOD** -> future.types.newlist.newlist.copy (Runtime class dictionary)
- future.types.newlist - **IMPORTS** -> sys (Runtime module namespace reference)
- future.types.newlist._builtin_list - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.sort (Runtime class dictionary)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.reverse (Runtime class dictionary)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.insert (Runtime class dictionary)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.remove (Runtime class dictionary)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.append (Runtime class dictionary)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.pop (Runtime class dictionary)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.extend (Runtime class dictionary)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.index (Runtime class dictionary)
- future.types.newlist._builtin_list - **DECLARES_METHOD** -> future.types.newlist._builtin_list.count (Runtime class dictionary)
- future.types.newlist - **IMPORTS** -> copy (Runtime module namespace reference)