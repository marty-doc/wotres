# future.builtins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.builtins
- **Objects:** 82
- **Updated:** 2026-12-02 10:59:58

## Objects

### future.builtins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/builtins/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "PY3", 
    "ascii", 
    "bytes", 
    "chr", 
    "dict", 
    "filter", 
    "hex", 
    "input", 
    "int", 
    "isinstance", 
    "iterators", 
    "list", 
    "map", 
    "max", 
    "min", 
    "misc", 
    "new_min_max", 
    "newnext", 
    "newround", 
    "newsuper", 
    "next", 
    "object", 
    "oct", 
    "open", 
    "pow", 
    "range", 
    "round", 
    "str", 
    "super", 
    "utils", 
    "zip"
  ]
}

**Additional Topics:** Python API and Object Model

### future.builtins.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### future.builtins.ascii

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

### future.builtins.bytes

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

### future.builtins.bytes.decode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.encode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.fromhex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, string)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable_of_bytes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.lower

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.maketrans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.rindex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.rstrip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.strip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.bytes.upper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.bytes"
}

**Additional Topics:** Python API and Object Model

### future.builtins.chr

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

### future.builtins.dict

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

### future.builtins.dict.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewitems() -> a set-like object providing a view on D's items

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.dict"
}

**Additional Topics:** User Interface, Python API and Object Model

### future.builtins.dict.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewkeys() -> a set-like object providing a view on D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.dict"
}

**Additional Topics:** User Interface, Python API and Object Model

### future.builtins.dict.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewvalues() -> an object providing a view on D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.dict"
}

**Additional Topics:** User Interface, Python API and Object Model

### future.builtins.filter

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

### future.builtins.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.filter"
}

**Additional Topics:** Python API and Object Model

### future.builtins.hex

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

### future.builtins.input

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

### future.builtins.int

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

### future.builtins.int.from_bytes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.int"
}

**Additional Topics:** Python API and Object Model

### future.builtins.int.to_bytes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.int"
}

**Additional Topics:** Python API and Object Model

### future.builtins.isinstance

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

### future.builtins.list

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

### future.builtins.list.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.list"
}

**Additional Topics:** Python API and Object Model

### future.builtins.list.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.list"
}

**Additional Topics:** Python API and Object Model

### future.builtins.map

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

### future.builtins.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.map"
}

**Additional Topics:** Maps and Environment, Python API and Object Model

### future.builtins.max

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.min

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.next

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.object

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

### future.builtins.object.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.object"
}

**Additional Topics:** Python API and Object Model

### future.builtins.oct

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

### future.builtins.open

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

### future.builtins.pow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.range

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

### future.builtins.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.builtins.range"
}

**Additional Topics:** Python API and Object Model

### future.builtins.round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.str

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

### future.builtins.str.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.format_map

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.isidentifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.isprintable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.maketrans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.str.translate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, table)

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.str"
}

**Additional Topics:** Python API and Object Model

### future.builtins.super

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typ=<object object at 0x0000000044C7CBB0>, type_or_obj=<object object at 0x0000000044C7CBB0>, framedepth=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.zip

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

### future.builtins.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "future.builtins.zip"
}

**Additional Topics:** Python API and Object Model

## Relationships

- future.builtins.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.builtins.map - **DECLARES_METHOD** -> future.builtins.map.next (Runtime class dictionary)
- future.builtins.object - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.builtins.object - **DECLARES_METHOD** -> future.builtins.object.next (Runtime class dictionary)
- future.builtins.str - **INHERITS** -> __builtin__.unicode (Runtime class __bases__)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.rpartition (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.endswith (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.splitlines (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.find (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.index (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.isprintable (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.format_map (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.rsplit (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.decode (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.split (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.encode (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.translate (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.startswith (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.replace (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.join (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.partition (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.rfind (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.maketrans (Runtime class dictionary)
- future.builtins.str - **DECLARES_METHOD** -> future.builtins.str.isidentifier (Runtime class dictionary)
- future.builtins - **IMPORTS** -> future.builtins.misc (Runtime module namespace reference)
- future.builtins - **IMPORTS** -> future.builtins.newround (Runtime module namespace reference)
- future.builtins - **IMPORTS** -> future.builtins.newsuper (Runtime module namespace reference)
- future.builtins - **IMPORTS** -> future.builtins.iterators (Runtime module namespace reference)
- future.builtins.list - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- future.builtins.list - **DECLARES_METHOD** -> future.builtins.list.clear (Runtime class dictionary)
- future.builtins.list - **DECLARES_METHOD** -> future.builtins.list.copy (Runtime class dictionary)
- future.builtins - **IMPORTS** -> future.utils (Runtime module namespace reference)
- future.builtins.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.builtins.zip - **DECLARES_METHOD** -> future.builtins.zip.next (Runtime class dictionary)
- future.builtins - **IMPORTS** -> future.builtins.new_min_max (Runtime module namespace reference)
- future.builtins.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- future.builtins.range - **DECLARES_METHOD** -> future.builtins.range.count (Runtime class dictionary)
- future.builtins.range - **DECLARES_METHOD** -> future.builtins.range.index (Runtime class dictionary)
- future.builtins.range - **DECLARES_PROPERTY** -> future.builtins.range.stop (Runtime property descriptor)
- future.builtins.range - **DECLARES_PROPERTY** -> future.builtins.range.start (Runtime property descriptor)
- future.builtins.range - **DECLARES_PROPERTY** -> future.builtins.range.step (Runtime property descriptor)
- future.builtins.range - **DECLARES_METHOD** -> future.builtins.range._newrange__getitem_slice (Runtime class dictionary)
- future.builtins.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- future.builtins.filter - **DECLARES_METHOD** -> future.builtins.filter.next (Runtime class dictionary)
- future.builtins.int - **INHERITS** -> __builtin__.long (Runtime class __bases__)
- future.builtins.int - **DECLARES_METHOD** -> future.builtins.int.to_bytes (Runtime class dictionary)
- future.builtins.int - **DECLARES_METHOD** -> future.builtins.int.from_bytes (Runtime class dictionary)
- future.builtins.bytes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.upper (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.rpartition (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.endswith (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.splitlines (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.strip (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.find (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.index (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.rindex (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.decode (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.split (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.rstrip (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.encode (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.startswith (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.fromhex (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.replace (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.rsplit (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.lower (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.join (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.partition (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.rfind (Runtime class dictionary)
- future.builtins.bytes - **DECLARES_METHOD** -> future.builtins.bytes.maketrans (Runtime class dictionary)
- future.builtins - **IMPORTS** -> future.builtins.newnext (Runtime module namespace reference)
- future.builtins.dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- future.builtins.dict - **DECLARES_METHOD** -> future.builtins.dict.values (Runtime class dictionary)
- future.builtins.dict - **DECLARES_METHOD** -> future.builtins.dict.keys (Runtime class dictionary)
- future.builtins.dict - **DECLARES_METHOD** -> future.builtins.dict.items (Runtime class dictionary)