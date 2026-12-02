# items.attributes_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.attributes_helpers
- **Objects:** 29
- **Updated:** 2026-12-02 11:20:04

## Objects

### items.attributes_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/attributes_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ALLOWED_ATTRS", 
    "ALLOWED_ATTR_PREFIXES", 
    "ALLOWED_DYNAMIC_ATTRS", 
    "ALLOWED_STATIC_ATTRS", 
    "AUTOSHOOT_ATTR_PREFIX", 
    "AUTOSHOOT_DYNAMIC_ATTRS", 
    "AggregatedCollectorHelper", 
    "DESCR_MODIFY_ATTR_PREFIX", 
    "DYNAMIC_ATTR_PREFIX", 
    "DescrModifyAttrsCheker", 
    "Dict", 
    "Iterable", 
    "List", 
    "MODIFIER_FILTER_TYPE", 
    "MODIFIER_TYPE", 
    "STATIC_ATTR_PREFIX", 
    "SingleCollectorHelper", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_parseAttrName", 
    "_xml", 
    "absolute_import", 
    "intern", 
    "isclose", 
    "iteritems", 
    "onCollectAttributes", 
    "readModifiers"
  ]
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.AUTOSHOOT_ATTR_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoShootAttrs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.AggregatedCollectorHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_APPLIERS", 
    "_EMPTY_CHECKER", 
    "_MERGERS", 
    "collect", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.AggregatedCollectorHelper.collect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.attributes_helpers.AggregatedCollectorHelper"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.AggregatedCollectorHelper.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (opType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.attributes_helpers.AggregatedCollectorHelper"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.DESCR_MODIFY_ATTR_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

descrAttrs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.DYNAMIC_ATTR_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dynAttrs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.DescrModifyAttrsCheker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.Dict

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

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.attributes_helpers.Dict"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.attributes_helpers.Iterable"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.attributes_helpers.List"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.MODIFIER_FILTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMMON", 
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.MODIFIER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ADD", 
    "MUL", 
    "SET"
  ], 
  "bases": []
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.STATIC_ATTR_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

miscAttrs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.SingleCollectorHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_APPLIERS", 
    "_EMPTY_CHECKER", 
    "collect", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.SingleCollectorHelper.collect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.attributes_helpers.SingleCollectorHelper"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.SingleCollectorHelper.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (opType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.attributes_helpers.SingleCollectorHelper"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.Tuple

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

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.attributes_helpers.Tuple"
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers._parseAttrName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (complexName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, XML and Game Configuration

### items.attributes_helpers.isclose

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.onCollectAttributes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### items.attributes_helpers.readModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

## Relationships

- items.attributes_helpers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.attributes_helpers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- items.attributes_helpers.List - **DECLARES_METHOD** -> items.attributes_helpers.List._gorg (Runtime class dictionary)
- items.attributes_helpers.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.attributes_helpers.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.attributes_helpers.Dict - **DECLARES_METHOD** -> items.attributes_helpers.Dict._gorg (Runtime class dictionary)
- items.attributes_helpers.SingleCollectorHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.SingleCollectorHelper - **DECLARES_METHOD** -> items.attributes_helpers.SingleCollectorHelper.collect (Runtime class dictionary)
- items.attributes_helpers.SingleCollectorHelper - **DECLARES_METHOD** -> items.attributes_helpers.SingleCollectorHelper.isEmpty (Runtime class dictionary)
- items.attributes_helpers.AggregatedCollectorHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.AggregatedCollectorHelper - **DECLARES_METHOD** -> items.attributes_helpers.AggregatedCollectorHelper.collect (Runtime class dictionary)
- items.attributes_helpers.AggregatedCollectorHelper - **DECLARES_METHOD** -> items.attributes_helpers.AggregatedCollectorHelper.isEmpty (Runtime class dictionary)
- items.attributes_helpers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.attributes_helpers.Tuple - **DECLARES_METHOD** -> items.attributes_helpers.Tuple._gorg (Runtime class dictionary)
- items.attributes_helpers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.attributes_helpers.DescrModifyAttrsCheker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- items.attributes_helpers.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- items.attributes_helpers.Iterable - **DECLARES_METHOD** -> items.attributes_helpers.Iterable._gorg (Runtime class dictionary)