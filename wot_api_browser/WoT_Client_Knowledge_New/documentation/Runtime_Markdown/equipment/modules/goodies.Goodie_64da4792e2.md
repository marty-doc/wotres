# goodies.Goodie

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.Goodie
- **Objects:** 20
- **Updated:** 2026-12-02 11:00:05

## Objects

### goodies.Goodie

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/Goodie.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Dict", 
    "GOODIE_STATE", 
    "Goodie", 
    "LOG_DEBUG_DEV", 
    "Tuple", 
    "absolute_import", 
    "chain", 
    "decrementExpirationsInOrder", 
    "mergeExpirationsInto", 
    "time", 
    "viewitems"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.Dict"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.GOODIE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Goodie

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "counter", 
    "expirations", 
    "finishTime", 
    "isActive", 
    "isEffectFinished", 
    "isExpirable", 
    "isExpired", 
    "splitExpirations", 
    "state", 
    "toPdata", 
    "uid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Goodie.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.Goodie"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Goodie.isEffectFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.Goodie"
}

**Additional Topics:** Visual Effects, Store and Purchases

### goodies.Goodie.Goodie.isExpirable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.Goodie"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Goodie.isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.Goodie"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Goodie.splitExpirations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.Goodie"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Goodie.toPdata

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.Goodie"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### goodies.Goodie.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.Tuple"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.chain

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

**Additional Topics:** Store and Purchases

### goodies.Goodie.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.chain"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodie.chain"
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.decrementExpirationsInOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (amountToRemove, oldExpirations)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.mergeExpirationsInto

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (source, target)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.Goodie.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- goodies.Goodie.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.Goodie.chain - **DECLARES_METHOD** -> goodies.Goodie.chain.from_iterable (Runtime class dictionary)
- goodies.Goodie.chain - **DECLARES_METHOD** -> goodies.Goodie.chain.next (Runtime class dictionary)
- goodies.Goodie.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- goodies.Goodie.Tuple - **DECLARES_METHOD** -> goodies.Goodie.Tuple._gorg (Runtime class dictionary)
- goodies.Goodie.Goodie - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.Goodie.Goodie - **DECLARES_METHOD** -> goodies.Goodie.Goodie.toPdata (Runtime class dictionary)
- goodies.Goodie.Goodie - **DECLARES_METHOD** -> goodies.Goodie.Goodie.isExpirable (Runtime class dictionary)
- goodies.Goodie.Goodie - **DECLARES_METHOD** -> goodies.Goodie.Goodie.splitExpirations (Runtime class dictionary)
- goodies.Goodie.Goodie - **DECLARES_METHOD** -> goodies.Goodie.Goodie.isActive (Runtime class dictionary)
- goodies.Goodie.Goodie - **DECLARES_METHOD** -> goodies.Goodie.Goodie.isExpired (Runtime class dictionary)
- goodies.Goodie.Goodie - **DECLARES_METHOD** -> goodies.Goodie.Goodie.isEffectFinished (Runtime class dictionary)
- goodies.Goodie.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- goodies.Goodie.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- goodies.Goodie.Dict - **DECLARES_METHOD** -> goodies.Goodie.Dict._gorg (Runtime class dictionary)
- goodies.Goodie - **IMPORTS** -> time (Runtime module namespace reference)