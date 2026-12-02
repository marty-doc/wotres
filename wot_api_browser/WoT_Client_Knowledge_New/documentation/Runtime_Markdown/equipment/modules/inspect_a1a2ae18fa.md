# inspect

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/inspect
- **Objects:** 113
- **Updated:** 2026-12-02 11:20:01

## Objects

### inspect

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/inspect.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "ArgInfo", 
    "ArgSpec", 
    "Arguments", 
    "Attribute", 
    "BlockFinder", 
    "CO_GENERATOR", 
    "CO_NESTED", 
    "CO_NEWLOCALS", 
    "CO_NOFREE", 
    "CO_OPTIMIZED", 
    "CO_VARARGS", 
    "CO_VARKEYWORDS", 
    "EndOfBlock", 
    "ModuleInfo", 
    "TPFLAGS_IS_ABSTRACT", 
    "Traceback", 
    "_filesbymodname", 
    "_searchbases", 
    "attrgetter", 
    "classify_class_attrs", 
    "cleandoc", 
    "currentframe", 
    "dis", 
    "findsource", 
    "formatargspec", 
    "formatargvalues", 
    "getabsfile", 
    "getargs", 
    "getargspec", 
    "getargvalues", 
    "getblock", 
    "getcallargs", 
    "getclasstree", 
    "getcomments", 
    "getdoc", 
    "getfile", 
    "getframeinfo", 
    "getinnerframes", 
    "getlineno", 
    "getmembers", 
    "getmodule", 
    "getmoduleinfo", 
    "getmodulename", 
    "getmro", 
    "getouterframes", 
    "getsource", 
    "getsourcefile", 
    "getsourcelines", 
    "imp", 
    "indentsize", 
    "isabstract", 
    "isbuiltin", 
    "isclass", 
    "iscode", 
    "isdatadescriptor", 
    "isframe", 
    "isfunction", 
    "isgenerator", 
    "isgeneratorfunction", 
    "isgetsetdescriptor", 
    "ismemberdescriptor", 
    "ismethod", 
    "ismethoddescriptor", 
    "ismodule", 
    "isroutine", 
    "istraceback", 
    "joinseq", 
    "linecache", 
    "modulesbyfile", 
    "namedtuple", 
    "os", 
    "re", 
    "stack", 
    "string", 
    "strseq", 
    "sys", 
    "tokenize", 
    "trace", 
    "types", 
    "walktree"
  ]
}

**Additional Topics:** Python API and Object Model

### inspect.ArgInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ArgInfo(args, varargs, keywords, locals)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "keywords", 
    "locals", 
    "varargs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Python API and Object Model

### inspect.ArgInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Documentation:**

Return a new OrderedDict which maps field names to their values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ArgInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ArgInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ArgInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ArgInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ArgInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgInfo.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgInfo.keywords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgInfo.locals

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgInfo.varargs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgSpec

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ArgSpec(args, varargs, keywords, defaults)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "defaults", 
    "keywords", 
    "varargs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Python API and Object Model

### inspect.ArgSpec._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Documentation:**

Return a new OrderedDict which maps field names to their values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ArgSpec"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgSpec._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ArgSpec object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ArgSpec"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgSpec._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ArgSpec object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ArgSpec"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgSpec.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgSpec"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgSpec.defaults

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgSpec"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgSpec.keywords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgSpec"
}

**Additional Topics:** Python API and Object Model

### inspect.ArgSpec.varargs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgSpec"
}

**Additional Topics:** Python API and Object Model

### inspect.Arguments

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Arguments(args, varargs, keywords)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "keywords", 
    "varargs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Python API and Object Model

### inspect.Arguments._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Documentation:**

Return a new OrderedDict which maps field names to their values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Arguments"
}

**Additional Topics:** Python API and Object Model

### inspect.Arguments._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Arguments object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Arguments"
}

**Additional Topics:** Python API and Object Model

### inspect.Arguments._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Arguments object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Arguments"
}

**Additional Topics:** Python API and Object Model

### inspect.Arguments.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Arguments"
}

**Additional Topics:** Python API and Object Model

### inspect.Arguments.keywords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Arguments"
}

**Additional Topics:** Python API and Object Model

### inspect.Arguments.varargs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Arguments"
}

**Additional Topics:** Python API and Object Model

### inspect.Attribute

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Attribute(name, kind, defining_class, object)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "defining_class", 
    "kind", 
    "name", 
    "object"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.Attribute._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Documentation:**

Return a new OrderedDict which maps field names to their values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Attribute"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.Attribute._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Attribute object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Attribute"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.Attribute._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Attribute object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Attribute"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.Attribute.defining_class

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Attribute"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.Attribute.kind

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Attribute"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.Attribute.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Attribute"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.Attribute.object

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Attribute"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.BlockFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "tokeneater"
  ], 
  "bases": []
}

**Additional Topics:** Python API and Object Model

### inspect.BlockFinder.tokeneater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type, token, srow_scol, erow_ecol, line)

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.BlockFinder"
}

**Additional Topics:** Python API and Object Model

### inspect.CO_GENERATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model

### inspect.CO_NESTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model

### inspect.CO_NEWLOCALS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model

### inspect.CO_NOFREE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model

### inspect.CO_OPTIMIZED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model

### inspect.CO_VARARGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model

### inspect.CO_VARKEYWORDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model

### inspect.EndOfBlock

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

**Additional Topics:** Python API and Object Model

### inspect.ModuleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModuleInfo(name, suffix, mode, module_type)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "mode", 
    "module_type", 
    "name", 
    "suffix"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model

### inspect.ModuleInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Documentation:**

Return a new OrderedDict which maps field names to their values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ModuleInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ModuleInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModuleInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ModuleInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ModuleInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModuleInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.ModuleInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ModuleInfo.mode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ModuleInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model

### inspect.ModuleInfo.module_type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ModuleInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ModuleInfo.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ModuleInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.ModuleInfo.suffix

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ModuleInfo"
}

**Additional Topics:** Python API and Object Model

### inspect.TPFLAGS_IS_ABSTRACT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1048576

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Python API and Object Model

### inspect.Traceback

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Traceback(filename, lineno, function, code_context, index)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "code_context", 
    "filename", 
    "function", 
    "index", 
    "lineno"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Localization and Text, Logging and Diagnostics, Python API and Object Model

### inspect.Traceback._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Documentation:**

Return a new OrderedDict which maps field names to their values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Traceback"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### inspect.Traceback._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Traceback object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Traceback"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### inspect.Traceback._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Traceback object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "inspect.Traceback"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### inspect.Traceback.code_context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics, Python API and Object Model

### inspect.Traceback.filename

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### inspect.Traceback.function

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### inspect.Traceback.index

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### inspect.Traceback.lineno

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### inspect._searchbases

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls, accum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.attrgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Client-Server Communication, XML and Game Configuration

### inspect.classify_class_attrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.cleandoc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (doc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.currentframe

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

_getframe([depth]) -> frameobject

Return a frame object from the call stack.  If optional integer depth is
given, return the frame object that many calls below the top of the stack.
If that is deeper than the call stack, ValueError is raised.  The default
for depth is zero, returning the frame at the top of the call stack.

This function should be used for internal and specialized
purposes only.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### inspect.findsource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.formatargspec

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.formatargvalues

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getabsfile

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getargs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (co)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getargvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (frame)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getblock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lines)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getcallargs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, *positional, **named)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### inspect.getclasstree

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getcomments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getdoc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getfile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getframeinfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getinnerframes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getlineno

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (frame)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getmembers

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getmodule

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getmoduleinfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getmodulename

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getmro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getouterframes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getsource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getsourcefile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.getsourcelines

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.indentsize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (line)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isabstract

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isbuiltin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.iscode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isdatadescriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.isframe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isfunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isgenerator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isgeneratorfunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isgetsetdescriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.ismemberdescriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.ismethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.ismethoddescriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### inspect.ismodule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.isroutine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.istraceback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### inspect.joinseq

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seq)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.namedtuple

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.stack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (context=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.strseq

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.trace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (context=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### inspect.walktree

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (classes, children, parent)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- inspect.ArgInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- inspect.ArgInfo - **DECLARES_METHOD** -> inspect.ArgInfo._make (Runtime class dictionary)
- inspect.ArgInfo - **DECLARES_PROPERTY** -> inspect.ArgInfo.args (Runtime property descriptor)
- inspect.ArgInfo - **DECLARES_METHOD** -> inspect.ArgInfo._replace (Runtime class dictionary)
- inspect.ArgInfo - **DECLARES_METHOD** -> inspect.ArgInfo._asdict (Runtime class dictionary)
- inspect.ArgInfo - **DECLARES_PROPERTY** -> inspect.ArgInfo.varargs (Runtime property descriptor)
- inspect.ArgInfo - **DECLARES_PROPERTY** -> inspect.ArgInfo.keywords (Runtime property descriptor)
- inspect.ArgInfo - **DECLARES_PROPERTY** -> inspect.ArgInfo.locals (Runtime property descriptor)
- inspect.ArgSpec - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- inspect.ArgSpec - **DECLARES_METHOD** -> inspect.ArgSpec._make (Runtime class dictionary)
- inspect.ArgSpec - **DECLARES_PROPERTY** -> inspect.ArgSpec.args (Runtime property descriptor)
- inspect.ArgSpec - **DECLARES_METHOD** -> inspect.ArgSpec._replace (Runtime class dictionary)
- inspect.ArgSpec - **DECLARES_METHOD** -> inspect.ArgSpec._asdict (Runtime class dictionary)
- inspect.ArgSpec - **DECLARES_PROPERTY** -> inspect.ArgSpec.varargs (Runtime property descriptor)
- inspect.ArgSpec - **DECLARES_PROPERTY** -> inspect.ArgSpec.keywords (Runtime property descriptor)
- inspect.ArgSpec - **DECLARES_PROPERTY** -> inspect.ArgSpec.defaults (Runtime property descriptor)
- inspect - **IMPORTS** -> imp (Runtime module namespace reference)
- inspect.attrgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- inspect - **IMPORTS** -> re (Runtime module namespace reference)
- inspect.Arguments - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- inspect.Arguments - **DECLARES_METHOD** -> inspect.Arguments._make (Runtime class dictionary)
- inspect.Arguments - **DECLARES_PROPERTY** -> inspect.Arguments.args (Runtime property descriptor)
- inspect.Arguments - **DECLARES_METHOD** -> inspect.Arguments._replace (Runtime class dictionary)
- inspect.Arguments - **DECLARES_METHOD** -> inspect.Arguments._asdict (Runtime class dictionary)
- inspect.Arguments - **DECLARES_PROPERTY** -> inspect.Arguments.varargs (Runtime property descriptor)
- inspect.Arguments - **DECLARES_PROPERTY** -> inspect.Arguments.keywords (Runtime property descriptor)
- inspect.BlockFinder - **DECLARES_METHOD** -> inspect.BlockFinder.tokeneater (Runtime class dictionary)
- inspect.Traceback - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- inspect.Traceback - **DECLARES_PROPERTY** -> inspect.Traceback.function (Runtime property descriptor)
- inspect.Traceback - **DECLARES_METHOD** -> inspect.Traceback._make (Runtime class dictionary)
- inspect.Traceback - **DECLARES_METHOD** -> inspect.Traceback._replace (Runtime class dictionary)
- inspect.Traceback - **DECLARES_PROPERTY** -> inspect.Traceback.lineno (Runtime property descriptor)
- inspect.Traceback - **DECLARES_METHOD** -> inspect.Traceback._asdict (Runtime class dictionary)
- inspect.Traceback - **DECLARES_PROPERTY** -> inspect.Traceback.index (Runtime property descriptor)
- inspect.Traceback - **DECLARES_PROPERTY** -> inspect.Traceback.filename (Runtime property descriptor)
- inspect.Traceback - **DECLARES_PROPERTY** -> inspect.Traceback.code_context (Runtime property descriptor)
- inspect - **IMPORTS** -> string (Runtime module namespace reference)
- inspect - **IMPORTS** -> tokenize (Runtime module namespace reference)
- inspect - **IMPORTS** -> sys (Runtime module namespace reference)
- inspect.EndOfBlock - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- inspect.ModuleInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- inspect.ModuleInfo - **DECLARES_PROPERTY** -> inspect.ModuleInfo.suffix (Runtime property descriptor)
- inspect.ModuleInfo - **DECLARES_METHOD** -> inspect.ModuleInfo._make (Runtime class dictionary)
- inspect.ModuleInfo - **DECLARES_METHOD** -> inspect.ModuleInfo._replace (Runtime class dictionary)
- inspect.ModuleInfo - **DECLARES_METHOD** -> inspect.ModuleInfo._asdict (Runtime class dictionary)
- inspect.ModuleInfo - **DECLARES_PROPERTY** -> inspect.ModuleInfo.name (Runtime property descriptor)
- inspect.ModuleInfo - **DECLARES_PROPERTY** -> inspect.ModuleInfo.mode (Runtime property descriptor)
- inspect.ModuleInfo - **DECLARES_PROPERTY** -> inspect.ModuleInfo.module_type (Runtime property descriptor)
- inspect - **IMPORTS** -> types (Runtime module namespace reference)
- inspect.Attribute - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- inspect.Attribute - **DECLARES_METHOD** -> inspect.Attribute._make (Runtime class dictionary)
- inspect.Attribute - **DECLARES_PROPERTY** -> inspect.Attribute.object (Runtime property descriptor)
- inspect.Attribute - **DECLARES_METHOD** -> inspect.Attribute._replace (Runtime class dictionary)
- inspect.Attribute - **DECLARES_METHOD** -> inspect.Attribute._asdict (Runtime class dictionary)
- inspect.Attribute - **DECLARES_PROPERTY** -> inspect.Attribute.defining_class (Runtime property descriptor)
- inspect.Attribute - **DECLARES_PROPERTY** -> inspect.Attribute.kind (Runtime property descriptor)
- inspect.Attribute - **DECLARES_PROPERTY** -> inspect.Attribute.name (Runtime property descriptor)
- inspect - **IMPORTS** -> linecache (Runtime module namespace reference)
- inspect - **IMPORTS** -> os (Runtime module namespace reference)
- inspect - **IMPORTS** -> dis (Runtime module namespace reference)