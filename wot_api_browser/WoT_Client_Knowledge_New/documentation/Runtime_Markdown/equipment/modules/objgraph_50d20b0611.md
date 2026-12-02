# objgraph

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/objgraph
- **Objects:** 53
- **Updated:** 2026-12-02 11:22:09

## Objects

### objgraph

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/objgraph.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "IS_INTERACTIVE", 
    "InstanceType", 
    "StringIO", 
    "_edge_label", 
    "_find_chain", 
    "_get_obj_type", 
    "_gradient", 
    "_is_identifier", 
    "_isinstance", 
    "_long_typename", 
    "_name_or_repr", 
    "_obj_label", 
    "_obj_node_id", 
    "_present_graph", 
    "_program_in_path", 
    "_quote", 
    "_safe_repr", 
    "_short_repr", 
    "_short_typename", 
    "_show_graph", 
    "absolute_import", 
    "at", 
    "at_addrs", 
    "by_type", 
    "codecs", 
    "collections", 
    "count", 
    "division", 
    "find_backref_chain", 
    "find_ref_chain", 
    "gc", 
    "get_leaking_objects", 
    "get_new_ids", 
    "growth", 
    "inspect", 
    "is_proper_module", 
    "iteritems", 
    "itertools", 
    "most_common_types", 
    "operator", 
    "os", 
    "print_function", 
    "re", 
    "show_backrefs", 
    "show_chain", 
    "show_growth", 
    "show_most_common_types", 
    "show_refs", 
    "subprocess", 
    "sys", 
    "tempfile", 
    "types", 
    "typestats"
  ]
}

### objgraph.IS_INTERACTIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### objgraph.InstanceType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

instance(class[, dict])

Create an instance without calling its __init__() method.
The class must be a classic class.
If present, dict must be a dictionary or None.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 79, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### objgraph.InstanceType.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.InstanceType"
}

### objgraph.StringIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "close", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "seek", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### objgraph.StringIO.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.isatty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.tell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph.StringIO.writelines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "objgraph.StringIO"
}

### objgraph._edge_label

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._find_chain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._get_obj_type

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._gradient

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (start_color, end_color, depth, max_depth)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._is_identifier

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._isinstance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object, classinfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._long_typename

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._name_or_repr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._obj_label

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._obj_node_id

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### objgraph._present_graph

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._program_in_path

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (program)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### objgraph._quote

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._safe_repr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._short_repr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._short_typename

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph._show_graph

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.at

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (addr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.at_addrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (address_set)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.by_type

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.count

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.find_backref_chain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.find_ref_chain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.get_leaking_objects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (objects=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.get_new_ids

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skip_update=False, limit=10, sortby=deltas, shortnames=, file=, _state={})

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.growth

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (limit=10, peak_stats={}, shortnames=True, filter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.is_proper_module

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.iteritems

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

D.iteritems() -> an iterator over the (key, value) items of D

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.most_common_types

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (limit=10, objects=, shortnames=True, filter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.show_backrefs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.show_chain

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*chains, **kw)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.show_growth

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (limit=10, peak_stats=, shortnames=True, file=, filter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.show_most_common_types

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (limit=10, objects=, shortnames=True, file=, filter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.show_refs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### objgraph.typestats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (objects=, shortnames=True, filter=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- objgraph - **IMPORTS** -> subprocess (Runtime module namespace reference)
- objgraph - **IMPORTS** -> gc (Runtime module namespace reference)
- objgraph - **IMPORTS** -> operator (Runtime module namespace reference)
- objgraph - **IMPORTS** -> tempfile (Runtime module namespace reference)
- objgraph - **IMPORTS** -> re (Runtime module namespace reference)
- objgraph - **IMPORTS** -> collections (Runtime module namespace reference)
- objgraph - **IMPORTS** -> types (Runtime module namespace reference)
- objgraph - **IMPORTS** -> inspect (Runtime module namespace reference)
- objgraph - **IMPORTS** -> sys (Runtime module namespace reference)
- objgraph - **IMPORTS** -> codecs (Runtime module namespace reference)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.isatty (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.truncate (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.read (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.writelines (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.readlines (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.next (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.write (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.flush (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.close (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.readline (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.getvalue (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.seek (Runtime class dictionary)
- objgraph.StringIO - **DECLARES_METHOD** -> objgraph.StringIO.tell (Runtime class dictionary)
- objgraph.InstanceType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- objgraph.InstanceType - **DECLARES_METHOD** -> objgraph.InstanceType.next (Runtime class dictionary)
- objgraph - **IMPORTS** -> itertools (Runtime module namespace reference)
- objgraph - **IMPORTS** -> os (Runtime module namespace reference)