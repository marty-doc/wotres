# future.builtins.newsuper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.builtins.newsuper
- **Objects:** 8
- **Updated:** 2026-12-02 10:59:58

## Objects

### future.builtins.newsuper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/builtins/newsuper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FunctionType", 
    "PY26", 
    "PY3", 
    "_SENTINEL", 
    "_builtin_super", 
    "absolute_import", 
    "find_owner", 
    "newsuper", 
    "superm", 
    "sys"
  ]
}

**Additional Topics:** Python API and Object Model

### future.builtins.newsuper.FunctionType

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

**Additional Topics:** Python API and Object Model

### future.builtins.newsuper.PY26

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### future.builtins.newsuper.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### future.builtins.newsuper._builtin_super

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

super(type, obj) -> bound super object; requires isinstance(obj, type)
super(type) -> unbound super object
super(type, type2) -> bound super object; requires issubclass(type2, type)
Typical use to call a cooperative superclass method:
class C(B):
    def meth(self, arg):
        super(C, self).meth(arg)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### future.builtins.newsuper.find_owner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.newsuper.newsuper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typ=<object object at 0x0000000044C7CBB0>, type_or_obj=<object object at 0x0000000044C7CBB0>, framedepth=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.newsuper.superm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- future.builtins.newsuper - **IMPORTS** -> sys (Runtime module namespace reference)
- future.builtins.newsuper._builtin_super - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.builtins.newsuper.FunctionType - **INHERITS** -> __builtin__.object (Runtime class __bases__)