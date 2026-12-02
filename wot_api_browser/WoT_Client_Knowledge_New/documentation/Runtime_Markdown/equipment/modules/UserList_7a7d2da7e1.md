# UserList

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/UserList
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:08

## Objects

### UserList

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/UserList.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "UserList", 
    "collections"
  ]
}

### UserList.UserList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_UserList__cast", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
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
    "_abcoll.MutableSequence"
  ]
}

### UserList.UserList._UserList__cast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.insert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, i, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.reverse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

### UserList.UserList.sort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "UserList.UserList"
}

## Relationships

- UserList.UserList - **INHERITS** -> _abcoll.MutableSequence (Runtime class __bases__)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList._UserList__cast (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.append (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.index (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.sort (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.extend (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.pop (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.count (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.insert (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.reverse (Runtime class dictionary)
- UserList.UserList - **DECLARES_METHOD** -> UserList.UserList.remove (Runtime class dictionary)
- UserList - **IMPORTS** -> collections (Runtime module namespace reference)