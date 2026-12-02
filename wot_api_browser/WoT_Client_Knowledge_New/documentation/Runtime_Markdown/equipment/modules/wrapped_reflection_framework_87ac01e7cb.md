# wrapped_reflection_framework

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/wrapped_reflection_framework
- **Objects:** 8
- **Updated:** 2026-12-02 11:23:50

## Objects

### wrapped_reflection_framework

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/wrapped_reflection_framework.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IS_UE_EDITOR", 
    "ReflectionMetaclass", 
    "absolute_import", 
    "contextmanager", 
    "namedtuple", 
    "notifyPropertiesReset", 
    "reflectedNamedTuple"
  ]
}

### wrapped_reflection_framework.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### wrapped_reflection_framework.ReflectionMetaclass

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### wrapped_reflection_framework.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "wrapped_reflection_framework.ReflectionMetaclass"
}

**Additional Topics:** Python API and Object Model

### wrapped_reflection_framework.contextmanager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### wrapped_reflection_framework.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### wrapped_reflection_framework.notifyPropertiesReset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### wrapped_reflection_framework.reflectedNamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- wrapped_reflection_framework.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wrapped_reflection_framework.ReflectionMetaclass - **DECLARES_METHOD** -> wrapped_reflection_framework.ReflectionMetaclass.mro (Runtime class dictionary)