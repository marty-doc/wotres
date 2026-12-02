# builtins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/builtins
- **Objects:** 335
- **Updated:** 2026-12-02 10:57:51

## Objects

### builtins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/builtins/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 146, 
  "attribute_names": [
    "ArithmeticError", 
    "AssertionError", 
    "AttributeError", 
    "BaseException", 
    "BufferError", 
    "BytesWarning", 
    "DeprecationWarning", 
    "EOFError", 
    "Ellipsis", 
    "EnvironmentError", 
    "Exception", 
    "False", 
    "FloatingPointError", 
    "FutureWarning", 
    "GeneratorExit", 
    "IOError", 
    "ImportError", 
    "ImportWarning", 
    "IndentationError", 
    "IndexError", 
    "KeyError", 
    "KeyboardInterrupt", 
    "LookupError", 
    "MemoryError", 
    "NameError", 
    "None", 
    "NotImplemented", 
    "NotImplementedError", 
    "OSError", 
    "OverflowError", 
    "PendingDeprecationWarning", 
    "ReferenceError", 
    "RuntimeError", 
    "RuntimeWarning", 
    "StandardError", 
    "StopIteration", 
    "SyntaxError", 
    "SyntaxWarning", 
    "SystemError", 
    "SystemExit", 
    "TabError", 
    "True", 
    "TypeError", 
    "UnboundLocalError", 
    "UnicodeDecodeError", 
    "UnicodeEncodeError", 
    "UnicodeError", 
    "UnicodeTranslateError", 
    "UnicodeWarning", 
    "UserWarning", 
    "ValueError", 
    "Warning", 
    "WindowsError", 
    "ZeroDivisionError", 
    "abs", 
    "absolute_import", 
    "all", 
    "any", 
    "apply", 
    "ascii", 
    "basestring", 
    "bin", 
    "bool", 
    "buffer", 
    "bytearray", 
    "bytes", 
    "callable", 
    "chr", 
    "classmethod", 
    "cmp", 
    "coerce", 
    "compile", 
    "complex", 
    "delattr", 
    "dict", 
    "dir", 
    "divmod", 
    "enumerate", 
    "eval", 
    "execfile", 
    "file", 
    "filter", 
    "float", 
    "format", 
    "frozenset", 
    "getattr", 
    "globals", 
    "hasattr", 
    "hash", 
    "help", 
    "hex", 
    "id", 
    "input", 
    "int", 
    "intern", 
    "isinstance", 
    "issubclass", 
    "iter", 
    "len", 
    "list", 
    "locals", 
    "long", 
    "map", 
    "max", 
    "memoryview", 
    "min", 
    "next", 
    "object", 
    "oct", 
    "open", 
    "ord", 
    "pow", 
    "print", 
    "property", 
    "range", 
    "raw_input", 
    "reduce", 
    "reload", 
    "repr", 
    "reversed", 
    "round", 
    "set", 
    "setattr", 
    "slice", 
    "sorted", 
    "staticmethod", 
    "str", 
    "sum", 
    "super", 
    "sys", 
    "tuple", 
    "type", 
    "unichr", 
    "unicode", 
    "vars", 
    "xrange", 
    "zip"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.ArithmeticError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for arithmetic errors.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.AssertionError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Assertion failed.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.AttributeError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Attribute not found.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### builtins.BaseException

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Common base class for all exceptions

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "args", 
    "message"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.BufferError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Buffer error.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.BytesWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings about bytes and bytearray related problems, 
mostly related to comparing to str.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.DeprecationWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings about deprecated features.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.EOFError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Read beyond end of file.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.EnvironmentError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for I/O related errors.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "errno", 
    "filename", 
    "strerror"
  ], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Maps and Environment, Python API and Object Model

### builtins.Exception

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Common base class for all non-exit exceptions.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.False

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### builtins.FloatingPointError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Floating point operation failed.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

**Additional Topics:** Missions and Objectives, Python API and Object Model

### builtins.FutureWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings about constructs that will change semantically
in the future.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Python API and Object Model

### builtins.GeneratorExit

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Request that a generator exit.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Python API and Object Model

### builtins.IOError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

I/O operation failed.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

**Additional Topics:** Missions and Objectives, Python API and Object Model

### builtins.ImportError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Import can't find module, or can't find name in module.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.ImportWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings about probable mistakes in module imports

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.IndentationError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Improper indentation.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.SyntaxError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.IndexError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Sequence index out of range.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.LookupError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.KeyError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Mapping key not found.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "exceptions.LookupError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.KeyboardInterrupt

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Program interrupted by user.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

**Additional Topics:** Controls and Input, Python API and Object Model

### builtins.LookupError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for lookup errors.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.MemoryError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Out of memory.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.NameError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Name not found globally.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.None

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Python API and Object Model

### builtins.NotImplementedError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Method or function hasn't been implemented yet.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.RuntimeError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.OSError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OS system call failed.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Python API and Object Model

### builtins.OverflowError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Result too large to be represented.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.PendingDeprecationWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings about features which will be deprecated
in the future.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.ReferenceError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Weak ref proxy used after referent went away.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.RuntimeError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Unspecified run-time error.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.RuntimeWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings about dubious runtime behavior.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.StandardError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for all standard Python exceptions that do not represent
interpreter exiting.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.StopIteration

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Signal the end from iterator.next().

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.SyntaxError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Invalid syntax.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "filename", 
    "lineno", 
    "msg", 
    "offset", 
    "print_file_and_line", 
    "text"
  ], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.SyntaxWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings about dubious syntax.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.SystemError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Internal error in the Python interpreter.

Please report this to the Python maintainer, along with the traceback,
the Python version, and the hardware/OS platform and version.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Platform and System Integration, Logging and Diagnostics, Python API and Object Model

### builtins.SystemExit

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Request to exit from the interpreter.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "code"
  ], 
  "bases": [
    "exceptions.BaseException"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Python API and Object Model

### builtins.TabError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Improper mixture of spaces and tabs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IndentationError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.True

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### builtins.TypeError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Inappropriate argument type.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.UnboundLocalError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Local name referenced but not bound to a value.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.NameError"
  ]
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.UnicodeDecodeError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Unicode decoding error.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "encoding", 
    "end", 
    "object", 
    "reason", 
    "start"
  ], 
  "bases": [
    "exceptions.UnicodeError"
  ]
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.UnicodeEncodeError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Unicode encoding error.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "encoding", 
    "end", 
    "object", 
    "reason", 
    "start"
  ], 
  "bases": [
    "exceptions.UnicodeError"
  ]
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.UnicodeError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Unicode related error.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ValueError"
  ]
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.UnicodeTranslateError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Unicode translation error.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "encoding", 
    "end", 
    "object", 
    "reason", 
    "start"
  ], 
  "bases": [
    "exceptions.UnicodeError"
  ]
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.UnicodeWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings about Unicode related problems, mostly
related to conversion problems.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Localization and Text, Logging and Diagnostics, Python API and Object Model

### builtins.UserWarning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warnings generated by user code.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Warning"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.ValueError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Inappropriate argument value (of correct type).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.Warning

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Base class for warning categories.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### builtins.WindowsError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MS-Windows OS system call failed.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "errno", 
    "filename", 
    "strerror", 
    "winerror"
  ], 
  "bases": [
    "exceptions.OSError"
  ]
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Python API and Object Model

### builtins.ZeroDivisionError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Second argument to a division or modulo operation was zero.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ArithmeticError"
  ]
}

**Additional Topics:** Missions and Objectives, Python API and Object Model

### builtins.abs

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

abs(number) -> number

Return the absolute value of the argument.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.all

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

all(iterable) -> bool

Return True if bool(x) is True for all values x in the iterable.
If the iterable is empty, return True.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.any

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

any(iterable) -> bool

Return True if bool(x) is True for any x in the iterable.
If the iterable is empty, return False.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.apply

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

apply(object[, args[, kwargs]]) -> value

Call a callable object with positional arguments taken from the tuple args,
and keyword arguments taken from the optional dictionary kwargs.
Note that classes are callable, as are instances with a __call__() method.

Deprecated since release 2.3. Instead, use the extended call syntax:
    function(*args, **keywords).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Client-Server Communication

### builtins.ascii

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ascii(object) -> string

Return the same as repr().  In Python 3.x, the repr() result will
contain printable characters unescaped, while the ascii() result
will have such characters backslash-escaped.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.bin

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

bin(number) -> string

Return the binary representation of an integer or long integer.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.bool

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

bool(x) -> bool

Returns True when the argument x is true, False otherwise.
The builtins True and False are the only two instances of the class bool.
The class bool is a subclass of the class int, and cannot be subclassed.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.buffer

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

buffer(object [, offset[, size]])

Create a new buffer object which references the given object.
The buffer will reference a slice of the target object from the
start of the object (or at the specified offset). The slice will
extend to the end of the target object (or with the specified size).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

bytearray(iterable_of_ints) -> bytearray.
bytearray(string, encoding[, errors]) -> bytearray.
bytearray(bytes_or_bytearray) -> mutable copy of bytes_or_bytearray.
bytearray(memory_view) -> bytearray.

Construct a mutable bytearray object from:
  - an iterable yielding integers in range(256)
  - a text string encoded using the specified encoding
  - a bytes or a bytearray object
  - any object implementing the buffer API.

bytearray(int) -> bytearray.

Construct a zero-initialized bytearray of the given length.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "append", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "endswith", 
    "expandtabs", 
    "extend", 
    "find", 
    "fromhex", 
    "index", 
    "insert", 
    "isalnum", 
    "isalpha", 
    "isdigit", 
    "islower", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "pop", 
    "remove", 
    "replace", 
    "reverse", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Python API and Object Model

### builtins.bytearray.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.append(int) -> None

Append a single item to the end of B.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.capitalize() -> copy of B

Return a copy of B with only its first character capitalized (ASCII)
and the rest lower-cased.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.center(width[, fillchar]) -> copy of B

Return B centered in a string of length width.  Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.count(sub [,start [,end]]) -> int

Return the number of non-overlapping occurrences of subsection sub in
bytes B[start:end].  Optional arguments start and end are interpreted
as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.bytearray.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.decode([encoding[, errors]]) -> unicode object.

Decodes B using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme.  Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError.  Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.bytearray.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.endswith(suffix [,start [,end]]) -> bool

Return True if B ends with the specified suffix, False otherwise.
With optional start, test B beginning at that position.
With optional end, stop comparing B at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.expandtabs([tabsize]) -> copy of B

Return a copy of B where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.extend(iterable int) -> None

Append all the elements from the iterator or sequence to the
end of B.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.find(sub [,start [,end]]) -> int

Return the lowest index in B where subsection sub is found,
such that sub is contained within B[start,end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.bytearray.fromhex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

bytearray.fromhex(string) -> bytearray

Create a bytearray object from a string of hexadecimal numbers.
Spaces between two numbers are accepted.
Example: bytearray.fromhex('B9 01EF') -> bytearray(b'\xb9\x01\xef').

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.index(sub [,start [,end]]) -> int

Like B.find() but raise ValueError when the subsection is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.bytearray.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.insert(index, int) -> None

Insert a single item into the bytearray before the given index.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.isalnum() -> bool

Return True if all characters in B are alphanumeric
and there is at least one character in B, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.isalpha() -> bool

Return True if all characters in B are alphabetic
and there is at least one character in B, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.isdigit() -> bool

Return True if all characters in B are digits
and there is at least one character in B, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.islower() -> bool

Return True if all cased characters in B are lowercase and there is
at least one cased character in B, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.isspace() -> bool

Return True if all characters in B are whitespace
and there is at least one character in B, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.istitle() -> bool

Return True if B is a titlecased string and there is at least one
character in B, i.e. uppercase characters may only follow uncased
characters and lowercase characters only cased ones. Return False
otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.isupper() -> bool

Return True if all cased characters in B are uppercase and there is
at least one cased character in B, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.join(iterable_of_bytes) -> bytes

Concatenates any number of bytearray objects, with B in between each pair.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.ljust(width[, fillchar]) -> copy of B

Return B left justified in a string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.lower() -> copy of B

Return a copy of B with all ASCII characters converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.lstrip([bytes]) -> bytearray

Strip leading bytes contained in the argument.
If the argument is omitted, strip leading ASCII whitespace.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.partition(sep) -> (head, sep, tail)

Searches for the separator sep in B, and returns the part before it,
the separator itself, and the part after it.  If the separator is not
found, returns B and two empty bytearray objects.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.pop([index]) -> int

Remove and return a single item from B. If no index
argument is given, will pop the last value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.remove(int) -> None

Remove the first occurrence of a value in B.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.replace(old, new[, count]) -> bytes

Return a copy of B with all occurrences of subsection
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.bytearray.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.reverse() -> None

Reverse the order of the values in B in place.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.rfind(sub [,start [,end]]) -> int

Return the highest index in B where subsection sub is found,
such that sub is contained within B[start,end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.bytearray.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.rindex(sub [,start [,end]]) -> int

Like B.rfind() but raise ValueError when the subsection is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.bytearray.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.rjust(width[, fillchar]) -> copy of B

Return B right justified in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.rpartition(sep) -> (head, sep, tail)

Searches for the separator sep in B, starting at the end of B,
and returns the part before it, the separator itself, and the
part after it.  If the separator is not found, returns two empty
bytearray objects and B.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.rsplit(sep[, maxsplit]) -> list of bytearray

Return a list of the sections in B, using sep as the delimiter,
starting at the end of B and working to the front.
If sep is not given, B is split on ASCII whitespace characters
(space, tab, return, newline, formfeed, vertical tab).
If maxsplit is given, at most maxsplit splits are done.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.bytearray.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.rstrip([bytes]) -> bytearray

Strip trailing bytes contained in the argument.
If the argument is omitted, strip trailing ASCII whitespace.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.split([sep[, maxsplit]]) -> list of bytearray

Return a list of the sections in B, using sep as the delimiter.
If sep is not given, B is split on ASCII whitespace characters
(space, tab, return, newline, formfeed, vertical tab).
If maxsplit is given, at most maxsplit splits are done.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.bytearray.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.splitlines(keepends=False) -> list of lines

Return a list of the lines in B, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.startswith(prefix [,start [,end]]) -> bool

Return True if B starts with the specified prefix, False otherwise.
With optional start, test B beginning at that position.
With optional end, stop comparing B at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.strip([bytes]) -> bytearray

Strip leading and trailing bytes contained in the argument.
If the argument is omitted, strip ASCII whitespace.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.swapcase() -> copy of B

Return a copy of B with uppercase ASCII characters converted
to lowercase ASCII and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.title() -> copy of B

Return a titlecased version of B, i.e. ASCII words start with uppercase
characters, all remaining cased characters have lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.translate(table[, deletechars]) -> bytearray

Return a copy of B, where all characters occurring in the
optional argument deletechars are removed, and the remaining
characters have been mapped through the given translation
table, which must be a bytes object of length 256.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.bytearray.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.upper() -> copy of B

Return a copy of B with all ASCII characters converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytearray.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

B.zfill(width) -> copy of B

Pad a numeric string B with zeros on the left, to fill a field
of the specified width.  B is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytearray"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "fromhex", 
    "index", 
    "join", 
    "lower", 
    "maketrans", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "unorderable_err", 
    "upper"
  ], 
  "bases": [
    "__builtin__.str"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.encode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.fromhex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, string)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable_of_bytes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.lower

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.maketrans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.rindex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.rstrip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.strip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.bytes.upper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### builtins.callable

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

callable(object) -> bool

Return whether the object is callable (i.e., some kind of function).
Note that classes are callable, as are instances with a __call__() method.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Client-Server Communication

### builtins.chr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.classmethod

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

classmethod(function) -> method

Convert a function to be a class method.

A class method receives the class as implicit first argument,
just like an instance method receives the instance.
To declare a class method, use this idiom:

  class C:
      @classmethod
      def f(cls, arg1, arg2, ...):
          ...

It can be called either on the class (e.g. C.f()) or on an instance
(e.g. C().f()).  The instance is ignored except for its class.
If a class method is called for a derived class, the derived class
object is passed as the implied first argument.

Class methods are different than C++ or Java static methods.
If you want those, see the staticmethod builtin.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### builtins.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.coerce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

coerce(x, y) -> (x1, y1)

Return a tuple consisting of the two numeric arguments converted to
a common type, using the same rules as used by arithmetic operations.
If coercion is not possible, raise TypeError.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Python API and Object Model

### builtins.compile

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

compile(source, filename, mode[, flags[, dont_inherit]]) -> code object

Compile the source string (a Python module, statement or expression)
into a code object that can be executed by the exec statement or eval().
The filename will be used for run-time error messages.
The mode must be 'exec' to compile a module, 'single' to compile a
single (interactive) statement, or 'eval' to compile an expression.
The flags argument, if present, controls which future statements influence
the compilation of the code.
The dont_inherit argument, if non-zero, stops the compilation inheriting
the effects of any future statements in effect in the code calling
compile; if absent or zero these statements do influence the compilation,
in addition to any features explicitly specified.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Visual Effects, Python API and Object Model

### builtins.complex

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

complex(real[, imag]) -> complex number

Create a complex number from a real part and an optional imaginary part.
This is equivalent to (real + imag*1j) where imag defaults to 0.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "conjugate", 
    "imag", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.complex.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

complex.conjugate() -> complex

Return the complex conjugate of its argument. (3-4j).conjugate() == 3+4j.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.complex"
}

**Additional Topics:** Python API and Object Model

### builtins.delattr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

delattr(object, name)

Delete a named attribute on an object; delattr(x, 'y') is equivalent to
``del x.y''.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### builtins.dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "items", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.dict.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewitems() -> a set-like object providing a view on D's items

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.dict"
}

**Additional Topics:** User Interface, Python API and Object Model

### builtins.dict.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewkeys() -> a set-like object providing a view on D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.dict"
}

**Additional Topics:** User Interface, Python API and Object Model

### builtins.dict.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewvalues() -> an object providing a view on D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.dict"
}

**Additional Topics:** User Interface, Python API and Object Model

### builtins.dir

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

dir([object]) -> list of strings

If called without an argument, return the names in the current scope.
Else, return an alphabetized list of names comprising (some of) the attributes
of the given object, and of attributes reachable from it.
If the object supplies a method named __dir__, it will be used; otherwise
the default dir() logic is used and returns:
  for a module object: the module's attributes.
  for a class object:  its attributes, and recursively the attributes
    of its bases.
  for any other object: its attributes, its class's attributes, and
    recursively the attributes of its class's base classes.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, XML and Game Configuration

### builtins.divmod

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

divmod(x, y) -> (quotient, remainder)

Return the tuple (x//y, x%y).  Invariant: div*y + mod == x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.enumerate

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

enumerate(iterable[, start]) -> iterator for index, value of iterable

Return an enumerate object.  iterable must be another object that supports
iteration.  The enumerate object yields pairs containing a count (from
start, which defaults to zero) and a value yielded by the iterable argument.
enumerate is useful for obtaining an indexed list:
    (0, seq[0]), (1, seq[1]), (2, seq[2]), ...

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.enumerate.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.enumerate"
}

**Additional Topics:** Python API and Object Model

### builtins.eval

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

eval(source[, globals[, locals]]) -> value

Evaluate the source in the context of globals and locals.
The source may be a string representing a Python expression
or a code object as returned by compile().
The globals must be a dictionary and locals can be any mapping,
defaulting to the current globals and locals.
If only globals is given, locals defaults to it.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.execfile

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

execfile(filename[, globals[, locals]])

Read and execute a Python script from a file.
The globals and locals are dictionaries, defaulting to the current
globals and locals.  If only globals is given, locals defaults to it.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.file

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

file(name[, mode[, buffering]]) -> file object

Open a file.  The mode can be 'r', 'w' or 'a' for reading (default),
writing or appending.  The file will be created if it doesn't exist
when opened for writing or appending; it will be truncated when
opened for writing.  Add a 'b' to the mode for binary files.
Add a '+' to the mode to allow simultaneous reading and writing.
If the buffering argument is given, 0 means unbuffered, 1 means line
buffered, and larger numbers specify the buffer size.  The preferred way
to open a file is with the builtin open() function.
Add a 'U' to mode to open the file for input with universal newline
support.  Any line ending in the input file will be seen as a '\n'
in Python.  Also, a file so opened gains the attribute 'newlines';
the value for this attribute is one of None (no newline read yet),
'\r', '\n', '\r\n' or a tuple containing all the newline types seen.

'U' cannot be combined with 'w' or '+' mode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "close", 
    "closed", 
    "encoding", 
    "errors", 
    "fileno", 
    "flush", 
    "isatty", 
    "mode", 
    "name", 
    "newlines", 
    "next", 
    "read", 
    "readinto", 
    "readline", 
    "readlines", 
    "seek", 
    "softspace", 
    "tell", 
    "truncate", 
    "write", 
    "writelines", 
    "xreadlines"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Controls and Input, Python API and Object Model, XML and Game Configuration

### builtins.file.close

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

close() -> None or (perhaps) an integer.  Close the file.

Sets data attribute .closed to True.  A closed file cannot be used for
further I/O operations.  close() may be called more than once without
error.  Some kinds of file objects (for example, opened by popen())
may return an exit status upon closing.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Python API and Object Model, XML and Game Configuration

### builtins.file.fileno

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fileno() -> integer "file descriptor".

This is needed for lower-level file interfaces, such os.read().

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### builtins.file.flush

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flush() -> None.  Flush the internal I/O buffer.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model

### builtins.file.isatty

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isatty() -> true or false.  True if the file is connected to a tty device.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model

### builtins.file.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model

### builtins.file.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

read([size]) -> read at most size bytes, returned as a string.

If the size argument is negative or omitted, read until EOF is reached.
Notice that when in non-blocking mode, less data than what was requested
may be returned, even if no size parameter was given.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives, Python API and Object Model

### builtins.file.readinto

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readinto() -> Undocumented.  Don't use this; it may go away.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model

### builtins.file.readline

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readline([size]) -> next line from the file, as a string.

Retain newline.  A non-negative size argument limits the maximum
number of bytes to return (an incomplete line may be returned then).
Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model

### builtins.file.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readlines([size]) -> list of strings, each a line from the file.

Call readline() repeatedly and return a list of the lines so read.
The optional size argument, if given, is an approximate bound on the
total number of bytes in the lines returned.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### builtins.file.seek

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

seek(offset[, whence]) -> None.  Move to new file position.

Argument offset is a byte count.  Optional argument whence defaults to
0 (offset from start of file, offset should be >= 0); other values are 1
(move relative to current position, positive or negative), and 2 (move
relative to end of file, usually negative, although many platforms allow
seeking beyond the end of a file).  If the file is opened in text mode,
only offsets returned by tell() are legal.  Use of other offsets causes
undefined behavior.
Note that not all file objects are seekable.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Battle Modes and Scenarios, Localization and Text, Platform and System Integration, Python API and Object Model

### builtins.file.tell

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tell() -> current file position, an integer (may be a long integer).

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model

### builtins.file.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

truncate([size]) -> None.  Truncate the file to at most size bytes.

Size defaults to the current file position, as returned by tell().

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model

### builtins.file.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(str) -> None.  Write string str to file.

Note that due to buffering, flush() or close() may be needed before
the file on disk reflects the data written.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Python API and Object Model

### builtins.file.writelines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writelines(sequence_of_strings) -> None.  Write the strings to the file.

Note that newlines are not added.  The sequence can be any iterable object
producing strings. This is equivalent to calling write() for each string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### builtins.file.xreadlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

xreadlines() -> returns self.

For backward compatibility. File objects now include the performance
optimizations previously implemented in the xreadlines module.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.file"
}

**Additional Topics:** Statistics and Analytics, Python API and Object Model

### builtins.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.filter"
}

**Additional Topics:** Python API and Object Model

### builtins.float

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

float(x) -> floating point number

Convert a string or number to a floating point number, if possible.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "as_integer_ratio", 
    "conjugate", 
    "fromhex", 
    "hex", 
    "imag", 
    "is_integer", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.float.as_integer_ratio

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

float.as_integer_ratio() -> (int, int)

Return a pair of integers, whose ratio is exactly equal to the original
float and with a positive denominator.
Raise OverflowError on infinities and a ValueError on NaNs.

>>> (10.0).as_integer_ratio()
(10, 1)
>>> (0.0).as_integer_ratio()
(0, 1)
>>> (-.25).as_integer_ratio()
(-1, 4)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.float"
}

**Additional Topics:** Python API and Object Model

### builtins.float.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self, the complex conjugate of any float.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.float"
}

**Additional Topics:** Python API and Object Model

### builtins.float.fromhex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

float.fromhex(string) -> float

Create a floating-point number from a hexadecimal string.
>>> float.fromhex('0x1.ffffp10')
2047.984375
>>> float.fromhex('-0x1p-1074')
-4.9406564584124654e-324

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.float"
}

**Additional Topics:** Python API and Object Model

### builtins.float.hex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

float.hex() -> string

Return a hexadecimal representation of a floating-point number.
>>> (-0.1).hex()
'-0x1.999999999999ap-4'
>>> 3.14159.hex()
'0x1.921f9f01b866ep+1'

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.float"
}

**Additional Topics:** Python API and Object Model

### builtins.float.is_integer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return True if the float is an integer.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.float"
}

**Additional Topics:** Python API and Object Model

### builtins.format

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

format(value[, format_spec]) -> string

Returns value.__format__(format_spec)
format_spec defaults to the empty string.
See the Format Specification Mini-Language section of help('FORMATTING') for
details.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.frozenset

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

frozenset() -> empty frozenset object
frozenset(iterable) -> frozenset object

Build an immutable unordered collection of unique elements.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "copy", 
    "difference", 
    "intersection", 
    "isdisjoint", 
    "issubset", 
    "issuperset", 
    "symmetric_difference", 
    "union"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.frozenset.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a shallow copy of a set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.frozenset"
}

**Additional Topics:** Python API and Object Model

### builtins.frozenset.difference

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the difference of two or more sets as a new set.

(i.e. all elements that are in this set but not the others.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.frozenset"
}

**Additional Topics:** Python API and Object Model

### builtins.frozenset.intersection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the intersection of two or more sets as a new set.

(i.e. elements that are common to all of the sets.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.frozenset"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.frozenset.isdisjoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return True if two sets have a null intersection.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.frozenset"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.frozenset.issubset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Report whether another set contains this set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.frozenset"
}

**Additional Topics:** Python API and Object Model

### builtins.frozenset.issuperset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Report whether this set contains another set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.frozenset"
}

**Additional Topics:** Python API and Object Model

### builtins.frozenset.symmetric_difference

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the symmetric difference of two sets as a new set.

(i.e. all elements that are in exactly one of the sets.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.frozenset"
}

**Additional Topics:** Statistics and Analytics, Python API and Object Model

### builtins.frozenset.union

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the union of sets as a new set.

(i.e. all elements that are in either set.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.frozenset"
}

**Additional Topics:** Python API and Object Model

### builtins.getattr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getattr(object, name[, default]) -> value

Get a named attribute from an object; getattr(x, 'y') is equivalent to x.y.
When a default argument is given, it is returned when the attribute doesn't
exist; without it, an exception is raised in that case.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model, XML and Game Configuration

### builtins.globals

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

globals() -> dictionary

Return the dictionary containing the current scope's global variables.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.hasattr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

hasattr(object, name) -> bool

Return whether the object has an attribute with the given name.
(This is done by calling getattr(object, name) and catching exceptions.)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Python API and Object Model, XML and Game Configuration

### builtins.hash

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

hash(object) -> integer

Return a hash value for the object.  Two objects with the same value have
the same hash value.  The reverse is not necessarily true, but likely.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.help

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.hex

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

hex(number) -> string

Return the hexadecimal representation of an integer or long integer.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.id

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

id(object) -> integer

Return the identity of an object.  This is guaranteed to be unique among
simultaneously existing objects.  (Hint: it's the object's memory address.)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model

### builtins.input

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

raw_input([prompt]) -> string

Read a string from standard input.  The trailing newline is stripped.
If the user hits EOF (Unix: Ctl-D, Windows: Ctl-Z+Return), raise EOFError.
On Unix, GNU readline is used if enabled.  The prompt string, if given,
is printed without a trailing newline before reading.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input, Platform and System Integration, Python API and Object Model

### builtins.int

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "from_bytes", 
    "to_bytes"
  ], 
  "bases": [
    "__builtin__.long"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.int.from_bytes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.int"
}

**Additional Topics:** Python API and Object Model

### builtins.int.to_bytes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.int"
}

**Additional Topics:** Python API and Object Model

### builtins.intern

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

**Additional Topics:** Python API and Object Model, Vehicle Physics and Movement

### builtins.isinstance

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

isinstance(object, class-or-type-or-tuple) -> bool

Return whether an object is an instance of a class or of a subclass thereof.
With a type as second argument, return whether that is the object's type.
The form using a tuple, isinstance(x, (A, B, ...)), is a shortcut for
isinstance(x, A) or isinstance(x, B) or ... (etc.).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Controls and Input, Python API and Object Model

### builtins.issubclass

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

issubclass(C, B) -> bool

Return whether class C is a subclass (i.e., a derived class) of class B.
When using a tuple as the second argument issubclass(X, (A, B, ...)),
is a shortcut for issubclass(X, A) or issubclass(X, B) or ... (etc.).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Controls and Input, Python API and Object Model

### builtins.iter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

iter(collection) -> iterator
iter(callable, sentinel) -> iterator

Get an iterator from an object.  In the first form, the argument must
supply its own iterator, or be a sequence.
In the second form, the callable is called until it returns the sentinel.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Client-Server Communication

### builtins.len

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

len(object) -> integer

Return the number of items of a sequence or collection.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.list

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

**Additional Topics:** Python API and Object Model

### builtins.list.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.list"
}

**Additional Topics:** Python API and Object Model

### builtins.list.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.list"
}

**Additional Topics:** Python API and Object Model

### builtins.locals

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

locals() -> dictionary

Update and return a dictionary containing the current scope's local variables.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.long"
}

**Additional Topics:** Python API and Object Model

### builtins.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.long"
}

**Additional Topics:** Python API and Object Model

### builtins.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment, Python API and Object Model

### builtins.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.map"
}

**Additional Topics:** Maps and Environment, Python API and Object Model

### builtins.max

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.memoryview

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

memoryview(object)

Create a new memoryview object which references the given object.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "format", 
    "itemsize", 
    "ndim", 
    "readonly", 
    "shape", 
    "strides", 
    "suboffsets", 
    "tobytes", 
    "tolist"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model

### builtins.memoryview.tobytes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.memoryview"
}

**Additional Topics:** User Interface, Python API and Object Model

### builtins.memoryview.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.memoryview"
}

**Additional Topics:** User Interface, Python API and Object Model

### builtins.min

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.next

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.object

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

**Additional Topics:** Python API and Object Model

### builtins.object.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.object"
}

**Additional Topics:** Python API and Object Model

### builtins.oct

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

oct(number) -> string

Return the octal representation of an integer or long integer.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.open

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Open file and return a stream.  Raise IOError upon failure.

file is either a text or byte string giving the name (and the path
if the file isn't in the current working directory) of the file to
be opened or an integer file descriptor of the file to be
wrapped. (If a file descriptor is given, it is closed when the
returned I/O object is closed, unless closefd is set to False.)

mode is an optional string that specifies the mode in which the file
is opened. It defaults to 'r' which means open for reading in text
mode.  Other common values are 'w' for writing (truncating the file if
it already exists), and 'a' for appending (which on some Unix systems,
means that all writes append to the end of the file regardless of the
current seek position). In text mode, if encoding is not specified the
encoding used is platform dependent. (For reading and writing raw
bytes use binary mode and leave encoding unspecified.) The available
modes are:

========= ===============================================================
Character Meaning
--------- ---------------------------------------------------------------
'r'       open for reading (default)
'w'       open for writing, truncating the file first
'a'       open for writing, appending to the end of the file if it exists
'b'       binary mode
't'       text mode (default)
'+'       open a disk file for updating (reading and writing)
'U'       universal newline mode (for backwards compatibility; unneeded
          for new code)
========= ===============================================================

The default mode is 'rt' (open for reading text). For binary random
access, the mode 'w+b' opens and truncates the file to 0 bytes, while
'r+b' opens the file without truncation.

Python distinguishes between files opened in binary and text modes,
even when the underlying operating system doesn't. Files opened in
binary mode (appending 'b' to the mode argument) return contents as
bytes objects without any decoding. In text mode (the

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Platform and System Integration, Python API and Object Model, Battle Modes and Scenarios

### builtins.ord

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ord(c) -> integer

Return the integer ordinal of a one-character string.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.pow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.print

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

print(value, ..., sep=' ', end='\n', file=sys.stdout)

Prints the values to a stream, or to sys.stdout by default.
Optional keyword arguments:
file: a file-like object (stream); defaults to the current sys.stdout.
sep:  string inserted between values, default a space.
end:  string appended after the last value, default a newline.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.property

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

property(fget=None, fset=None, fdel=None, doc=None) -> property attribute

fget is a function to be used for getting an attribute value, and likewise
fset is a function for setting, and fdel a function for del'ing, an
attribute.  Typical use is to define a managed attribute x:

class C(object):
    def getx(self): return self._x
    def setx(self, value): self._x = value
    def delx(self): del self._x
    x = property(getx, setx, delx, "I'm the 'x' property.")

Decorators make defining new properties or modifying existing ones easy:

class C(object):
    @property
    def x(self):
        "I am the 'x' property."
        return self._x
    @x.setter
    def x(self, value):
        self._x = value
    @x.deleter
    def x(self):
        del self._x

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "deleter", 
    "fdel", 
    "fget", 
    "fset", 
    "getter", 
    "setter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### builtins.property.deleter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Descriptor to change the deleter on a property.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.property"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### builtins.property.getter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Descriptor to change the getter on a property.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.property"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### builtins.property.setter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Descriptor to change the setter on a property.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.property"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### builtins.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.range"
}

**Additional Topics:** Python API and Object Model

### builtins.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.range"
}

**Additional Topics:** Python API and Object Model

### builtins.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.range"
}

**Additional Topics:** Python API and Object Model

### builtins.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "builtins.range"
}

**Additional Topics:** Python API and Object Model

### builtins.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "builtins.range"
}

**Additional Topics:** Python API and Object Model

### builtins.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "builtins.range"
}

**Additional Topics:** Python API and Object Model

### builtins.raw_input

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

raw_input([prompt]) -> string

Read a string from standard input.  The trailing newline is stripped.
If the user hits EOF (Unix: Ctl-D, Windows: Ctl-Z+Return), raise EOFError.
On Unix, GNU readline is used if enabled.  The prompt string, if given,
is printed without a trailing newline before reading.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input, Platform and System Integration, Python API and Object Model

### builtins.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.reload

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reload(module) -> module

Reload the module.  The module must have been successfully imported before.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.repr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

repr(object) -> string

Return the canonical string representation of the object.
For most object types, eval(repr(object)) == object.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.reversed

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

reversed(sequence) -> reverse iterator over values of the sequence

Return a reverse iterator

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.reversed.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.reversed"
}

**Additional Topics:** Python API and Object Model

### builtins.round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.set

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

**Additional Topics:** Python API and Object Model

### builtins.set.add

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to a set.

This has no effect if the element is already present.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Visual Effects, Python API and Object Model

### builtins.set.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from this set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a shallow copy of a set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.difference

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the difference of two or more sets as a new set.

(i.e. all elements that are in this set but not the others.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.difference_update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements of another set from this set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.discard

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove an element from a set if it is a member.

If the element is not a member, do nothing.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.intersection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the intersection of two or more sets as a new set.

(i.e. elements that are common to all of the sets.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.set.intersection_update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Update a set with the intersection of itself and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.set.isdisjoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return True if two sets have a null intersection.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, XML and Game Configuration

### builtins.set.issubset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Report whether another set contains this set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.issuperset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Report whether this set contains another set.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return an arbitrary set element.
Raises KeyError if the set is empty.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove an element from a set; it must be a member.

If the element is not a member, raise a KeyError.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.symmetric_difference

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the symmetric difference of two sets as a new set.

(i.e. all elements that are in exactly one of the sets.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Statistics and Analytics, Python API and Object Model

### builtins.set.symmetric_difference_update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Update a set with the symmetric difference of itself and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Statistics and Analytics, Python API and Object Model

### builtins.set.union

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the union of sets as a new set.

(i.e. all elements that are in either set.)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.set.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Update a set with the union of itself and others.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.set"
}

**Additional Topics:** Python API and Object Model

### builtins.setattr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setattr(object, name, value)

Set a named attribute on an object; setattr(x, 'y', v) is equivalent to
``x.y = v''.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### builtins.slice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

slice(stop)
slice(start, stop[, step])

Create a slice object.  This is used for extended slicing (e.g. a[0:10:2]).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "indices", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.slice.indices

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.indices(len) -> (start, stop, stride)

Assuming a sequence of length len, calculate the start and stop
indices, and the stride length of the extended slice described by
S. Out of bounds indices are clipped in a manner consistent with the
handling of normal slices.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.slice"
}

**Additional Topics:** Python API and Object Model

### builtins.sorted

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sorted(iterable, cmp=None, key=None, reverse=False) --> new sorted list

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.staticmethod

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

staticmethod(function) -> method

Convert a function to be a static method.

A static method does not receive an implicit first argument.
To declare a static method, use this idiom:

     class C:
         @staticmethod
         def f(arg1, arg2, ...):
             ...

It can be called either on the class (e.g. C.f()) or on an instance
(e.g. C().f()).  The instance is ignored except for its class.

Static methods in Python are similar to those found in Java or C++.
For a more advanced concept, see the classmethod builtin.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### builtins.str

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.str.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.format_map

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.isidentifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.isprintable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.maketrans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.str.translate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, table)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.str"
}

**Additional Topics:** Python API and Object Model

### builtins.sum

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sum(iterable[, start]) -> value

Return the sum of an iterable or sequence of numbers (NOT strings)
plus the value of 'start' (which defaults to 0).  When the sequence is
empty, return start.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.super

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typ=<object object at 0x0000000044C7CBB0>, type_or_obj=<object object at 0x0000000044C7CBB0>, framedepth=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.tuple

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

tuple() -> empty tuple
tuple(iterable) -> tuple initialized from iterable's items

If the argument is a tuple, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "count", 
    "index"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.tuple.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

T.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.tuple"
}

**Additional Topics:** Python API and Object Model

### builtins.tuple.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

T.index(value, [start, [stop]]) -> integer -- return first index of value.
Raises ValueError if the value is not present.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.tuple"
}

**Additional Topics:** Python API and Object Model

### builtins.type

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

### builtins.type.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.type"
}

**Additional Topics:** Python API and Object Model

### builtins.unichr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### builtins.vars

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

vars([object]) -> dictionary

Without arguments, equivalent to locals().
With an argument, equivalent to object.__dict__.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### builtins.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### builtins.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "builtins.zip"
}

**Additional Topics:** Python API and Object Model

## Relationships

- builtins.bytearray - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.upper (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.reverse (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.rsplit (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.startswith (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.lstrip (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.pop (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.replace (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.endswith (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.splitlines (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.remove (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.strip (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.isdigit (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.ljust (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.index (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.isalnum (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.rindex (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.capitalize (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.find (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.decode (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.isalpha (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.append (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.rstrip (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.extend (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.translate (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.istitle (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.rfind (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.insert (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.fromhex (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.rjust (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.swapcase (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.zfill (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.count (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.lower (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.join (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.center (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.split (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.partition (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.expandtabs (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.isspace (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.rpartition (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.islower (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.title (Runtime class dictionary)
- builtins.bytearray - **DECLARES_METHOD** -> builtins.bytearray.isupper (Runtime class dictionary)
- builtins.IndexError - **INHERITS** -> exceptions.LookupError (Runtime class __bases__)
- builtins.RuntimeError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.float - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.float - **DECLARES_METHOD** -> builtins.float.fromhex (Runtime class dictionary)
- builtins.float - **DECLARES_METHOD** -> builtins.float.as_integer_ratio (Runtime class dictionary)
- builtins.float - **DECLARES_METHOD** -> builtins.float.hex (Runtime class dictionary)
- builtins.float - **DECLARES_METHOD** -> builtins.float.is_integer (Runtime class dictionary)
- builtins.float - **DECLARES_METHOD** -> builtins.float.conjugate (Runtime class dictionary)
- builtins.GeneratorExit - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- builtins.StopIteration - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- builtins.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.upper (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.isnumeric (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.startswith (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.lstrip (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.rpartition (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.replace (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.isdigit (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.endswith (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.splitlines (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.expandtabs (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.strip (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.ljust (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.isdecimal (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.rjust (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.isalnum (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.rindex (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.capitalize (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.format (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.find (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.decode (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.isalpha (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.split (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.rstrip (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode._formatter_parser (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.translate (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.istitle (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.index (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.swapcase (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.islower (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.zfill (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.rsplit (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.encode (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.count (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.lower (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.join (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.center (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.partition (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.rfind (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.isspace (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode._formatter_field_name_split (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.title (Runtime class dictionary)
- builtins.unicode - **DECLARES_METHOD** -> builtins.unicode.isupper (Runtime class dictionary)
- builtins.enumerate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.enumerate - **DECLARES_METHOD** -> builtins.enumerate.next (Runtime class dictionary)
- builtins.memoryview - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.memoryview - **DECLARES_METHOD** -> builtins.memoryview.tobytes (Runtime class dictionary)
- builtins.memoryview - **DECLARES_METHOD** -> builtins.memoryview.tolist (Runtime class dictionary)
- builtins.ArithmeticError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.UnicodeError - **INHERITS** -> exceptions.ValueError (Runtime class __bases__)
- builtins.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.zip - **DECLARES_METHOD** -> builtins.zip.next (Runtime class dictionary)
- builtins.OSError - **INHERITS** -> exceptions.EnvironmentError (Runtime class __bases__)
- builtins.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.long - **DECLARES_METHOD** -> builtins.long.conjugate (Runtime class dictionary)
- builtins.long - **DECLARES_METHOD** -> builtins.long.bit_length (Runtime class dictionary)
- builtins.NameError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.int - **INHERITS** -> __builtin__.long (Runtime class __bases__)
- builtins.int - **DECLARES_METHOD** -> builtins.int.to_bytes (Runtime class dictionary)
- builtins.int - **DECLARES_METHOD** -> builtins.int.from_bytes (Runtime class dictionary)
- builtins.BytesWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- builtins.dict - **DECLARES_METHOD** -> builtins.dict.values (Runtime class dictionary)
- builtins.dict - **DECLARES_METHOD** -> builtins.dict.keys (Runtime class dictionary)
- builtins.dict - **DECLARES_METHOD** -> builtins.dict.items (Runtime class dictionary)
- builtins.IOError - **INHERITS** -> exceptions.EnvironmentError (Runtime class __bases__)
- builtins.type - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.type - **DECLARES_METHOD** -> builtins.type.mro (Runtime class dictionary)
- builtins.SystemExit - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- builtins.Exception - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- builtins.StandardError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- builtins.reversed - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.reversed - **DECLARES_METHOD** -> builtins.reversed.next (Runtime class dictionary)
- builtins.UnicodeEncodeError - **INHERITS** -> exceptions.UnicodeError (Runtime class __bases__)
- builtins.RuntimeWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.list - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- builtins.list - **DECLARES_METHOD** -> builtins.list.clear (Runtime class dictionary)
- builtins.list - **DECLARES_METHOD** -> builtins.list.copy (Runtime class dictionary)
- builtins.Warning - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- builtins.str - **INHERITS** -> __builtin__.unicode (Runtime class __bases__)
- builtins.str - **DECLARES_METHOD** -> builtins.str.rpartition (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.endswith (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.splitlines (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.find (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.index (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.isprintable (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.format_map (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.rsplit (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.decode (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.split (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.encode (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.translate (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.startswith (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.replace (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.join (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.partition (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.rfind (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.maketrans (Runtime class dictionary)
- builtins.str - **DECLARES_METHOD** -> builtins.str.isidentifier (Runtime class dictionary)
- builtins.KeyboardInterrupt - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- builtins.property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.property - **DECLARES_METHOD** -> builtins.property.getter (Runtime class dictionary)
- builtins.property - **DECLARES_METHOD** -> builtins.property.deleter (Runtime class dictionary)
- builtins.property - **DECLARES_METHOD** -> builtins.property.setter (Runtime class dictionary)
- builtins.MemoryError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.set - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.set - **DECLARES_METHOD** -> builtins.set.difference_update (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.symmetric_difference_update (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.isdisjoint (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.pop (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.update (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.issuperset (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.issubset (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.copy (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.intersection (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.difference (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.union (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.clear (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.discard (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.remove (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.intersection_update (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.add (Runtime class dictionary)
- builtins.set - **DECLARES_METHOD** -> builtins.set.symmetric_difference (Runtime class dictionary)
- builtins.ImportError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.UnicodeTranslateError - **INHERITS** -> exceptions.UnicodeError (Runtime class __bases__)
- builtins.KeyError - **INHERITS** -> exceptions.LookupError (Runtime class __bases__)
- builtins.SyntaxWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.PendingDeprecationWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.file - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.file - **DECLARES_METHOD** -> builtins.file.truncate (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.read (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.xreadlines (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.readlines (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.flush (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.close (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.isatty (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.readline (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.seek (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.fileno (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.writelines (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.readinto (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.next (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.write (Runtime class dictionary)
- builtins.file - **DECLARES_METHOD** -> builtins.file.tell (Runtime class dictionary)
- builtins.EnvironmentError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.BufferError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.LookupError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.DeprecationWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.FloatingPointError - **INHERITS** -> exceptions.ArithmeticError (Runtime class __bases__)
- builtins.UnicodeWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.tuple - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.tuple - **DECLARES_METHOD** -> builtins.tuple.count (Runtime class dictionary)
- builtins.tuple - **DECLARES_METHOD** -> builtins.tuple.index (Runtime class dictionary)
- builtins.buffer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.complex - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.complex - **DECLARES_METHOD** -> builtins.complex.conjugate (Runtime class dictionary)
- builtins.bool - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- builtins.ValueError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.IndentationError - **INHERITS** -> exceptions.SyntaxError (Runtime class __bases__)
- builtins.FutureWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.ImportWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.map - **DECLARES_METHOD** -> builtins.map.next (Runtime class dictionary)
- builtins.bytes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.upper (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.rpartition (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.endswith (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.splitlines (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.strip (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.find (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.index (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.rindex (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.decode (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.split (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.rstrip (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.encode (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.startswith (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.fromhex (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.replace (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.rsplit (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.lower (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.join (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.partition (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.rfind (Runtime class dictionary)
- builtins.bytes - **DECLARES_METHOD** -> builtins.bytes.maketrans (Runtime class dictionary)
- builtins.UnicodeDecodeError - **INHERITS** -> exceptions.UnicodeError (Runtime class __bases__)
- builtins.object - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.object - **DECLARES_METHOD** -> builtins.object.next (Runtime class dictionary)
- builtins.TabError - **INHERITS** -> exceptions.IndentationError (Runtime class __bases__)
- builtins - **IMPORTS** -> sys (Runtime module namespace reference)
- builtins.SyntaxError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.slice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.slice - **DECLARES_METHOD** -> builtins.slice.indices (Runtime class dictionary)
- builtins.frozenset - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.frozenset - **DECLARES_METHOD** -> builtins.frozenset.issubset (Runtime class dictionary)
- builtins.frozenset - **DECLARES_METHOD** -> builtins.frozenset.copy (Runtime class dictionary)
- builtins.frozenset - **DECLARES_METHOD** -> builtins.frozenset.issuperset (Runtime class dictionary)
- builtins.frozenset - **DECLARES_METHOD** -> builtins.frozenset.difference (Runtime class dictionary)
- builtins.frozenset - **DECLARES_METHOD** -> builtins.frozenset.isdisjoint (Runtime class dictionary)
- builtins.frozenset - **DECLARES_METHOD** -> builtins.frozenset.intersection (Runtime class dictionary)
- builtins.frozenset - **DECLARES_METHOD** -> builtins.frozenset.union (Runtime class dictionary)
- builtins.frozenset - **DECLARES_METHOD** -> builtins.frozenset.symmetric_difference (Runtime class dictionary)
- builtins.ReferenceError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.AssertionError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.TypeError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.classmethod - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.SystemError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.UserWarning - **INHERITS** -> exceptions.Warning (Runtime class __bases__)
- builtins.ZeroDivisionError - **INHERITS** -> exceptions.ArithmeticError (Runtime class __bases__)
- builtins.UnboundLocalError - **INHERITS** -> exceptions.NameError (Runtime class __bases__)
- builtins.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.filter - **DECLARES_METHOD** -> builtins.filter.next (Runtime class dictionary)
- builtins.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- builtins.range - **DECLARES_METHOD** -> builtins.range.count (Runtime class dictionary)
- builtins.range - **DECLARES_METHOD** -> builtins.range.index (Runtime class dictionary)
- builtins.range - **DECLARES_PROPERTY** -> builtins.range.stop (Runtime property descriptor)
- builtins.range - **DECLARES_PROPERTY** -> builtins.range.start (Runtime property descriptor)
- builtins.range - **DECLARES_PROPERTY** -> builtins.range.step (Runtime property descriptor)
- builtins.range - **DECLARES_METHOD** -> builtins.range._newrange__getitem_slice (Runtime class dictionary)
- builtins.EOFError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.staticmethod - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.NotImplementedError - **INHERITS** -> exceptions.RuntimeError (Runtime class __bases__)
- builtins.BaseException - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- builtins.AttributeError - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- builtins.OverflowError - **INHERITS** -> exceptions.ArithmeticError (Runtime class __bases__)
- builtins.WindowsError - **INHERITS** -> exceptions.OSError (Runtime class __bases__)