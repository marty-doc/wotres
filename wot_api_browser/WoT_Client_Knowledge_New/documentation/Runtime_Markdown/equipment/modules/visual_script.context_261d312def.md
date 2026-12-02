# visual_script.context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.context
- **Objects:** 34
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ASPECT", 
    "Callable", 
    "DispatchersHolder", 
    "FunctionType", 
    "IS_DEVELOPMENT", 
    "IS_PROCESS_REPLAY", 
    "MetaData", 
    "Sequence", 
    "SoftException", 
    "Tuple", 
    "UnsupportedMemberException", 
    "VScriptContext", 
    "absolute_import", 
    "getargspec", 
    "getmembers", 
    "getmro", 
    "ismethod", 
    "lzip", 
    "vse_context_effect_forward_event", 
    "vse_event_out", 
    "vse_forward_event", 
    "vse_func_call", 
    "vse_get_param_property", 
    "vse_get_property", 
    "vse_set_property", 
    "wraps"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.context.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.context.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Localization and Text, Python API and Object Model

### visual_script.context.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.context.Callable"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Python API and Object Model

### visual_script.context.DispatchersHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.context.FunctionType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

function(code, globals[, name[, argdefs[, closure]]])

Create a function object from a code object and a dictionary.
The optional name string overrides the name from the code object.
The optional argdefs tuple specifies the default argument values.
The optional closure tuple supplies the bindings for free variables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "func_closure", 
    "func_code", 
    "func_defaults", 
    "func_dict", 
    "func_doc", 
    "func_globals", 
    "func_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.context.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Localization and Text

### visual_script.context.IS_PROCESS_REPLAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Localization and Text, Platform and System Integration, Replays and Battle Recording

### visual_script.context.MetaData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENT_OUT", 
    "FUNC_CALL", 
    "PROPERTY_GET", 
    "PROPERTY_PARAM_GET", 
    "PROPERTY_SET", 
    "UNDEFINED_SLOT_TYPE", 
    "make_res_record"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.context.MetaData.make_res_record

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (res_type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.context.MetaData"
}

**Additional Topics:** Localization and Text

### visual_script.context.Sequence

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
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.context.Sequence._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.context.Sequence"
}

**Additional Topics:** Localization and Text

### visual_script.context.SoftException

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

**Additional Topics:** Localization and Text, Logging and Diagnostics

### visual_script.context.Tuple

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

**Additional Topics:** Localization and Text

### visual_script.context.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.context.Tuple"
}

**Additional Topics:** Localization and Text

### visual_script.context.UnsupportedMemberException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### visual_script.context.VScriptContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.context.VScriptContext._is_sub_class_of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cls_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.context.VScriptContext"
}

**Additional Topics:** Localization and Text

### visual_script.context.VScriptContext._vse_aspect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.context.VScriptContext"
}

**Additional Topics:** Localization and Text

### visual_script.context.VScriptContext.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.context.VScriptContext"
}

**Additional Topics:** Damage and Destruction, Localization and Text

### visual_script.context.VScriptContext.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.context.VScriptContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.context.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.context.getmembers

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.context.getmro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.context.ismethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.context.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.context.vse_context_effect_forward_event

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, argsSpecs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Events and Handlers, Localization and Text

### visual_script.context.vse_event_out

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.context.vse_forward_event

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, argsSpecs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.context.vse_func_call

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (res, args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Localization and Text

### visual_script.context.vse_get_param_property

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (res, args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.context.vse_get_property

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.context.vse_set_property

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.context.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

## Relationships

- visual_script.context.VScriptContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.context.VScriptContext - **DECLARES_METHOD** -> visual_script.context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.context.VScriptContext - **DECLARES_PROPERTY** -> visual_script.context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.context.VScriptContext - **DECLARES_METHOD** -> visual_script.context.VScriptContext.destroy (Runtime class dictionary)
- visual_script.context.VScriptContext - **DECLARES_METHOD** -> visual_script.context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.context.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.context.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- visual_script.context.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- visual_script.context.Tuple - **DECLARES_METHOD** -> visual_script.context.Tuple._gorg (Runtime class dictionary)
- visual_script.context.DispatchersHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.context.Sequence - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- visual_script.context.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- visual_script.context.Sequence - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- visual_script.context.Sequence - **INHERITS** -> typing.Container (Runtime class __bases__)
- visual_script.context.Sequence - **DECLARES_METHOD** -> visual_script.context.Sequence._gorg (Runtime class dictionary)
- visual_script.context.UnsupportedMemberException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- visual_script.context.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- visual_script.context.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.context.Callable - **DECLARES_METHOD** -> visual_script.context.Callable._gorg (Runtime class dictionary)
- visual_script.context.FunctionType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.context.MetaData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.context.MetaData - **DECLARES_METHOD** -> visual_script.context.MetaData.make_res_record (Runtime class dictionary)