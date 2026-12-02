# copy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/copy
- **Objects:** 39
- **Updated:** 2026-12-02 10:58:49

## Objects

### copy

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/copy.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "Error", 
    "PyStringMap", 
    "_EmptyClass", 
    "_copy_dispatch", 
    "_copy_immutable", 
    "_copy_inst", 
    "_copy_with_constructor", 
    "_copy_with_copy_method", 
    "_deepcopy_atomic", 
    "_deepcopy_dict", 
    "_deepcopy_dispatch", 
    "_deepcopy_inst", 
    "_deepcopy_list", 
    "_deepcopy_method", 
    "_deepcopy_tuple", 
    "_keep_alive", 
    "_reconstruct", 
    "_test", 
    "copy", 
    "deepcopy", 
    "dispatch_table", 
    "error", 
    "name", 
    "t", 
    "weakref"
  ]
}

### copy.Error

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### copy.PyStringMap

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### copy._EmptyClass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": []
}

### copy._copy_immutable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._copy_inst

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._copy_with_constructor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._copy_with_copy_method

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._deepcopy_atomic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, memo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._deepcopy_dict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, memo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._deepcopy_inst

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, memo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._deepcopy_list

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, memo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._deepcopy_method

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, memo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._deepcopy_tuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, memo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._keep_alive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, memo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._reconstruct

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy._test

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy.error

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### copy.name

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CodeType

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### copy.t

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

set() -> new empty set object
set(iterable) -> new set object

Build an unordered collection of unique elements.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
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

### copy.t.add

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to a set.

This has no effect if the element is already present.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

**Additional Topics:** Visual Effects

### copy.t.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from this set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a shallow copy of a set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.difference

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the difference of two or more sets as a new set.

(i.e. all elements that are in this set but not the others.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.difference_update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements of another set from this set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.discard

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove an element from a set if it is a member.

If the element is not a member, do nothing.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.intersection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the intersection of two or more sets as a new set.

(i.e. elements that are common to all of the sets.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### copy.t.intersection_update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Update a set with the intersection of itself and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### copy.t.isdisjoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return True if two sets have a null intersection.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### copy.t.issubset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Report whether another set contains this set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.issuperset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Report whether this set contains another set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return an arbitrary set element.
Raises KeyError if the set is empty.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove an element from a set; it must be a member.

If the element is not a member, raise a KeyError.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.symmetric_difference

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the symmetric difference of two sets as a new set.

(i.e. all elements that are in exactly one of the sets.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

**Additional Topics:** Statistics and Analytics

### copy.t.symmetric_difference_update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Update a set with the symmetric difference of itself and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

**Additional Topics:** Statistics and Analytics

### copy.t.union

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the union of sets as a new set.

(i.e. all elements that are in either set.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

### copy.t.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Update a set with the union of itself and others.

**Attributes and Metadata (JSON):**

{
  "owner_class": "copy.t"
}

## Relationships

- copy.Error - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- copy - **IMPORTS** -> weakref (Runtime module namespace reference)
- copy.t - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- copy.t - **DECLARES_METHOD** -> copy.t.difference_update (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.symmetric_difference_update (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.isdisjoint (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.pop (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.update (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.issuperset (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.issubset (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.copy (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.intersection (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.difference (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.union (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.clear (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.discard (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.remove (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.intersection_update (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.add (Runtime class dictionary)
- copy.t - **DECLARES_METHOD** -> copy.t.symmetric_difference (Runtime class dictionary)
- copy.error - **INHERITS** -> exceptions.Exception (Runtime class __bases__)