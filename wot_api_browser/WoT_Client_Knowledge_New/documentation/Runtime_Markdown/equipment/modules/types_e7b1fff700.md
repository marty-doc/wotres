# types

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/types
- **Objects:** 207
- **Updated:** 2026-12-02 11:23:11

## Objects

### types

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/types.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BooleanType", 
    "BufferType", 
    "BuiltinFunctionType", 
    "BuiltinMethodType", 
    "ClassType", 
    "CodeType", 
    "ComplexType", 
    "DictProxyType", 
    "DictType", 
    "DictionaryType", 
    "EllipsisType", 
    "FileType", 
    "FloatType", 
    "FrameType", 
    "FunctionType", 
    "GeneratorType", 
    "GetSetDescriptorType", 
    "InstanceType", 
    "IntType", 
    "LambdaType", 
    "ListType", 
    "LongType", 
    "MemberDescriptorType", 
    "MethodType", 
    "ModuleType", 
    "NoneType", 
    "NotImplementedType", 
    "ObjectType", 
    "SliceType", 
    "StringType", 
    "StringTypes", 
    "TracebackType", 
    "TupleType", 
    "TypeType", 
    "UnboundMethodType", 
    "UnicodeType", 
    "XRangeType"
  ]
}

### types.BooleanType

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

### types.BufferType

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

### types.BuiltinFunctionType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<attribute '__doc__' of 'builtin_function_or_method' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### types.BuiltinMethodType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<attribute '__doc__' of 'builtin_function_or_method' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration

### types.ClassType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

classobj(name, bases, dict)

Create a class object.  The name must be a string; the second argument
a tuple of classes, and the third a dictionary.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.CodeType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

code(argcount, nlocals, stacksize, flags, codestring, constants, names,
      varnames, filename, name, firstlineno, lnotab[, freevars[, cellvars]])

Create a code object.  Not for the faint of heart.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "co_argcount", 
    "co_cellvars", 
    "co_code", 
    "co_consts", 
    "co_filename", 
    "co_firstlineno", 
    "co_flags", 
    "co_freevars", 
    "co_lnotab", 
    "co_name", 
    "co_names", 
    "co_nlocals", 
    "co_stacksize", 
    "co_varnames"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.ComplexType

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

### types.ComplexType.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

complex.conjugate() -> complex

Return the complex conjugate of its argument. (3-4j).conjugate() == 3+4j.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ComplexType"
}

### types.DictProxyType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.DictProxyType.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictProxyType.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.get(k[,d]) -> D[k] if D.has_key(k), else d.  d defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictProxyType.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.has_key(k) -> True if D has a key k, else False

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictProxyType.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.items() -> list of D's (key, value) pairs, as 2-tuples

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictProxyType.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iteritems() -> an iterator over the (key, value) items of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictProxyType.iterkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iterkeys() -> an iterator over the keys of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictProxyType.itervalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.itervalues() -> an iterator over the values of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictProxyType.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.keys() -> list of D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictProxyType.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.values() -> list of D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictProxyType"
}

### types.DictType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

dict() -> new empty dictionary
dict(mapping) -> new dictionary initialized from a mapping object's
    (key, value) pairs
dict(iterable) -> new dictionary initialized as if via:
    d = {}
    for k, v in iterable:
        d[k] = v
dict(**kwargs) -> new dictionary initialized with the name=value pairs
    in the keyword argument list.  For example:  dict(one=1, two=2)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.DictType.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.clear() -> None.  Remove all items from D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dict.fromkeys(S[,v]) -> New dict with keys from S and values equal to v.
v defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.get(k[,d]) -> D[k] if k in D, else d.  d defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.has_key(k) -> True if D has a key k, else False

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.items() -> list of D's (key, value) pairs, as 2-tuples

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iteritems() -> an iterator over the (key, value) items of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.iterkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iterkeys() -> an iterator over the keys of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.itervalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.itervalues() -> an iterator over the values of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.keys() -> list of D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.pop(k[,d]) -> v, remove specified key and return the corresponding value.
If key is not found, d is returned if given, otherwise KeyError is raised

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.popitem() -> (k, v), remove and return some (key, value) pair as a
2-tuple; but raise KeyError if D is empty.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.setdefault(k[,d]) -> D.get(k,d), also set D[k]=d if k not in D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.update([E, ]**F) -> None.  Update D from dict/iterable E and F.
If E present and has a .keys() method, does:     for k in E: D[k] = E[k]
If E present and lacks .keys() method, does:     for (k, v) in E: D[k] = v
In either case, this is followed by: for k in F: D[k] = F[k]

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.values() -> list of D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

### types.DictType.viewitems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewitems() -> a set-like object providing a view on D's items

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

**Additional Topics:** User Interface

### types.DictType.viewkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewkeys() -> a set-like object providing a view on D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

**Additional Topics:** User Interface

### types.DictType.viewvalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewvalues() -> an object providing a view on D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictType"
}

**Additional Topics:** User Interface

### types.DictionaryType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

dict() -> new empty dictionary
dict(mapping) -> new dictionary initialized from a mapping object's
    (key, value) pairs
dict(iterable) -> new dictionary initialized as if via:
    d = {}
    for k, v in iterable:
        d[k] = v
dict(**kwargs) -> new dictionary initialized with the name=value pairs
    in the keyword argument list.  For example:  dict(one=1, two=2)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.DictionaryType.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.clear() -> None.  Remove all items from D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dict.fromkeys(S[,v]) -> New dict with keys from S and values equal to v.
v defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.get(k[,d]) -> D[k] if k in D, else d.  d defaults to None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.has_key(k) -> True if D has a key k, else False

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.items() -> list of D's (key, value) pairs, as 2-tuples

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iteritems() -> an iterator over the (key, value) items of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.iterkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.iterkeys() -> an iterator over the keys of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.itervalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.itervalues() -> an iterator over the values of D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.keys() -> list of D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.pop(k[,d]) -> v, remove specified key and return the corresponding value.
If key is not found, d is returned if given, otherwise KeyError is raised

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.popitem() -> (k, v), remove and return some (key, value) pair as a
2-tuple; but raise KeyError if D is empty.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.setdefault(k[,d]) -> D.get(k,d), also set D[k]=d if k not in D

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.update([E, ]**F) -> None.  Update D from dict/iterable E and F.
If E present and has a .keys() method, does:     for k in E: D[k] = E[k]
If E present and lacks .keys() method, does:     for (k, v) in E: D[k] = v
In either case, this is followed by: for k in F: D[k] = F[k]

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.values() -> list of D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

### types.DictionaryType.viewitems

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewitems() -> a set-like object providing a view on D's items

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

**Additional Topics:** User Interface

### types.DictionaryType.viewkeys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewkeys() -> a set-like object providing a view on D's keys

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

**Additional Topics:** User Interface

### types.DictionaryType.viewvalues

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.viewvalues() -> an object providing a view on D's values

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.DictionaryType"
}

**Additional Topics:** User Interface

### types.EllipsisType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.FileType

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

**Additional Topics:** Battle Modes and Scenarios, Controls and Input, XML and Game Configuration

### types.FileType.close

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
  "owner_class": "types.FileType"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, XML and Game Configuration

### types.FileType.fileno

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fileno() -> integer "file descriptor".

This is needed for lower-level file interfaces, such os.read().

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### types.FileType.flush

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flush() -> None.  Flush the internal I/O buffer.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

### types.FileType.isatty

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isatty() -> true or false.  True if the file is connected to a tty device.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

### types.FileType.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

### types.FileType.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

read([size]) -> read at most size bytes, returned as a string.

If the size argument is negative or omitted, read until EOF is reached.
Notice that when in non-blocking mode, less data than what was requested
may be returned, even if no size parameter was given.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives

### types.FileType.readinto

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readinto() -> Undocumented.  Don't use this; it may go away.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

### types.FileType.readline

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readline([size]) -> next line from the file, as a string.

Retain newline.  A non-negative size argument limits the maximum
number of bytes to return (an incomplete line may be returned then).
Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

### types.FileType.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readlines([size]) -> list of strings, each a line from the file.

Call readline() repeatedly and return a list of the lines so read.
The optional size argument, if given, is an approximate bound on the
total number of bytes in the lines returned.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

**Additional Topics:** Client-Server Communication

### types.FileType.seek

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
  "owner_class": "types.FileType"
}

**Additional Topics:** Battle Modes and Scenarios, Localization and Text, Platform and System Integration

### types.FileType.tell

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tell() -> current file position, an integer (may be a long integer).

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

### types.FileType.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

truncate([size]) -> None.  Truncate the file to at most size bytes.

Size defaults to the current file position, as returned by tell().

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

### types.FileType.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(str) -> None.  Write string str to file.

Note that due to buffering, flush() or close() may be needed before
the file on disk reflects the data written.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

### types.FileType.writelines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writelines(sequence_of_strings) -> None.  Write the strings to the file.

Note that newlines are not added.  The sequence can be any iterable object
producing strings. This is equivalent to calling write() for each string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

**Additional Topics:** Client-Server Communication

### types.FileType.xreadlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

xreadlines() -> returns self.

For backward compatibility. File objects now include the performance
optimizations previously implemented in the xreadlines module.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FileType"
}

**Additional Topics:** Statistics and Analytics

### types.FloatType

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

### types.FloatType.as_integer_ratio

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
  "owner_class": "types.FloatType"
}

### types.FloatType.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self, the complex conjugate of any float.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FloatType"
}

### types.FloatType.fromhex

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
  "owner_class": "types.FloatType"
}

### types.FloatType.hex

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
  "owner_class": "types.FloatType"
}

### types.FloatType.is_integer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return True if the float is an integer.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.FloatType"
}

### types.FrameType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "f_back", 
    "f_builtins", 
    "f_code", 
    "f_exc_traceback", 
    "f_exc_type", 
    "f_exc_value", 
    "f_globals", 
    "f_lasti", 
    "f_lineno", 
    "f_locals", 
    "f_restricted", 
    "f_trace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.FunctionType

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

### types.GeneratorType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "close", 
    "gi_code", 
    "gi_frame", 
    "gi_running", 
    "next", 
    "send", 
    "throw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.GeneratorType.close

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

close() -> raise GeneratorExit inside generator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.GeneratorType"
}

### types.GeneratorType.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.GeneratorType"
}

### types.GeneratorType.send

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

send(arg) -> send 'arg' into generator,
return next yielded value or raise StopIteration.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.GeneratorType"
}

### types.GeneratorType.throw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

throw(typ[,val[,tb]]) -> raise exception in generator,
return next yielded value or raise StopIteration.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.GeneratorType"
}

**Additional Topics:** Logging and Diagnostics

### types.GetSetDescriptorType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<attribute '__doc__' of 'getset_descriptor' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration, Python API and Object Model

### types.InstanceType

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

### types.InstanceType.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.InstanceType"
}

### types.IntType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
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

**Additional Topics:** Localization and Text

### types.IntType.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int.bit_length() -> int

Number of bits necessary to represent self in binary.
>>> bin(37)
'0b100101'
>>> (37).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.IntType"
}

### types.IntType.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any int.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.IntType"
}

### types.LambdaType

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

### types.ListType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

list() -> new empty list
list(iterable) -> new list initialized from iterable's items

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "append", 
    "count", 
    "extend", 
    "index", 
    "insert", 
    "pop", 
    "remove", 
    "reverse", 
    "sort"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.ListType.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.append(object) -- append object to end

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.ListType.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.ListType.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.extend(iterable) -- extend list by appending elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.ListType.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.index(value, [start, [stop]]) -> integer -- return first index of value.
Raises ValueError if the value is not present.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.ListType.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.insert(index, object) -- insert object before index

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.ListType.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.pop([index]) -> item -- remove and return item at index (default last).
Raises IndexError if list is empty or index is out of range.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.ListType.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.remove(value) -- remove first occurrence of value.
Raises ValueError if the value is not present.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.ListType.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.ListType.sort

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

L.sort(cmp=None, key=None, reverse=False) -- stable sort *IN PLACE*;
cmp(x, y) -> -1, 0, 1

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.ListType"
}

### types.LongType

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

**Additional Topics:** Localization and Text

### types.LongType.bit_length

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
  "owner_class": "types.LongType"
}

### types.LongType.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.LongType"
}

### types.MemberDescriptorType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<attribute '__doc__' of 'member_descriptor' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration, Python API and Object Model

### types.MethodType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

instancemethod(function, instance, class)

Create an instance method object.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.ModuleType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

module(name[, doc])

Create a module object.
The name must be a string; the optional doc argument can have any type.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.NoneType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.NotImplementedType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.ObjectType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": []
}

### types.SliceType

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

### types.SliceType.indices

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
  "owner_class": "types.SliceType"
}

### types.StringType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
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

### types.StringType._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> string

Return a copy of the string S with only its first character
capitalized.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> string

Return S centered in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
string S[start:end].  Optional arguments start and end are interpreted
as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> object

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

**Additional Topics:** Localization and Text

### types.StringType.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> object

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that is able to handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

**Additional Topics:** Localization and Text

### types.StringType.endswith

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
  "owner_class": "types.StringType"
}

### types.StringType.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> string

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.find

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
  "owner_class": "types.StringType"
}

### types.StringType.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> string

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. uppercase characters may only follow uncased
characters and lowercase characters only cased ones. Return False
otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> string

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> string

Return S left-justified in a string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> string

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> string or unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

**Additional Topics:** Localization and Text

### types.StringType.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> string

Return a copy of string S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.rfind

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
  "owner_class": "types.StringType"
}

### types.StringType.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> string

Return S right-justified in a string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in the string S, using sep as the
delimiter string, starting at the end of the string and working
to the front.  If maxsplit is given, at most maxsplit splits are
done. If sep is not specified or is None, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> string or unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

**Additional Topics:** Localization and Text

### types.StringType.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in the string S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are removed
from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.startswith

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
  "owner_class": "types.StringType"
}

### types.StringType.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> string or unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is unicode, S will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

**Additional Topics:** Localization and Text

### types.StringType.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> string

Return a copy of the string S with uppercase characters
converted to lowercase and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> string

Return a titlecased version of S, i.e. words start with uppercase
characters, all remaining cased characters have lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table [,deletechars]) -> string

Return a copy of the string S, where all characters occurring
in the optional argument deletechars are removed, and the
remaining characters have been mapped through the given
translation table, which must be a string of length 256 or None.
If the table argument is None, no translation is applied and
the operation simply removes the characters in deletechars.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

**Additional Topics:** Localization and Text, Missions and Objectives

### types.StringType.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> string

Return a copy of the string S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.StringType.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> string

Pad a numeric string S with zeros on the left, to fill a field
of the specified width.  The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.StringType"
}

### types.TracebackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "tb_frame", 
    "tb_lasti", 
    "tb_lineno", 
    "tb_next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### types.TupleType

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

### types.TupleType.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

T.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.TupleType"
}

### types.TupleType.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

T.index(value, [start, [stop]]) -> integer -- return first index of value.
Raises ValueError if the value is not present.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.TupleType"
}

### types.TypeType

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

### types.TypeType.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.TypeType"
}

### types.UnboundMethodType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

instancemethod(function, instance, class)

Create an instance method object.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### types.UnicodeType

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

**Additional Topics:** Localization and Text

### types.UnicodeType._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.decode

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.encode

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.endswith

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.find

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.istitle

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.rfind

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.rsplit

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.split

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.startswith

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.strip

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.translate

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
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.UnicodeType.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "types.UnicodeType"
}

**Additional Topics:** Localization and Text

### types.XRangeType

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

## Relationships

- types.DictType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.DictType - **DECLARES_METHOD** -> types.DictType.get (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.keys (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.update (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.pop (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.has_key (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.viewkeys (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.popitem (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.copy (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.setdefault (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.viewitems (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.fromkeys (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.items (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.clear (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.viewvalues (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.values (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.itervalues (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.iterkeys (Runtime class dictionary)
- types.DictType - **DECLARES_METHOD** -> types.DictType.iteritems (Runtime class dictionary)
- types.NotImplementedType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.IntType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.IntType - **DECLARES_METHOD** -> types.IntType.conjugate (Runtime class dictionary)
- types.IntType - **DECLARES_METHOD** -> types.IntType.bit_length (Runtime class dictionary)
- types.DictProxyType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.has_key (Runtime class dictionary)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.keys (Runtime class dictionary)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.items (Runtime class dictionary)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.get (Runtime class dictionary)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.copy (Runtime class dictionary)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.values (Runtime class dictionary)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.itervalues (Runtime class dictionary)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.iterkeys (Runtime class dictionary)
- types.DictProxyType - **DECLARES_METHOD** -> types.DictProxyType.iteritems (Runtime class dictionary)
- types.TypeType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.TypeType - **DECLARES_METHOD** -> types.TypeType.mro (Runtime class dictionary)
- types.BooleanType - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- types.MemberDescriptorType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.ModuleType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.XRangeType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.EllipsisType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.GetSetDescriptorType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.BuiltinFunctionType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.CodeType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.ListType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.ListType - **DECLARES_METHOD** -> types.ListType.sort (Runtime class dictionary)
- types.ListType - **DECLARES_METHOD** -> types.ListType.reverse (Runtime class dictionary)
- types.ListType - **DECLARES_METHOD** -> types.ListType.insert (Runtime class dictionary)
- types.ListType - **DECLARES_METHOD** -> types.ListType.remove (Runtime class dictionary)
- types.ListType - **DECLARES_METHOD** -> types.ListType.append (Runtime class dictionary)
- types.ListType - **DECLARES_METHOD** -> types.ListType.pop (Runtime class dictionary)
- types.ListType - **DECLARES_METHOD** -> types.ListType.extend (Runtime class dictionary)
- types.ListType - **DECLARES_METHOD** -> types.ListType.index (Runtime class dictionary)
- types.ListType - **DECLARES_METHOD** -> types.ListType.count (Runtime class dictionary)
- types.TupleType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.TupleType - **DECLARES_METHOD** -> types.TupleType.count (Runtime class dictionary)
- types.TupleType - **DECLARES_METHOD** -> types.TupleType.index (Runtime class dictionary)
- types.UnboundMethodType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.FrameType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.FileType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.FileType - **DECLARES_METHOD** -> types.FileType.truncate (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.read (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.xreadlines (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.readlines (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.flush (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.close (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.isatty (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.readline (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.seek (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.fileno (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.writelines (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.readinto (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.next (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.write (Runtime class dictionary)
- types.FileType - **DECLARES_METHOD** -> types.FileType.tell (Runtime class dictionary)
- types.StringType - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- types.StringType - **DECLARES_METHOD** -> types.StringType.upper (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.startswith (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.lstrip (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.capitalize (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.rpartition (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.replace (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.endswith (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.splitlines (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.expandtabs (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.strip (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.isdigit (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.ljust (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.index (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.isalnum (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.rindex (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.format (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.find (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.decode (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.isalpha (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.split (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.rstrip (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.encode (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType._formatter_parser (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.translate (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.istitle (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.rjust (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.swapcase (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.islower (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.zfill (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.rsplit (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.count (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.lower (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.join (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.center (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.partition (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.rfind (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.isspace (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType._formatter_field_name_split (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.title (Runtime class dictionary)
- types.StringType - **DECLARES_METHOD** -> types.StringType.isupper (Runtime class dictionary)
- types.LongType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.LongType - **DECLARES_METHOD** -> types.LongType.conjugate (Runtime class dictionary)
- types.LongType - **DECLARES_METHOD** -> types.LongType.bit_length (Runtime class dictionary)
- types.BuiltinMethodType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.BufferType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.TracebackType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.FloatType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.FloatType - **DECLARES_METHOD** -> types.FloatType.fromhex (Runtime class dictionary)
- types.FloatType - **DECLARES_METHOD** -> types.FloatType.as_integer_ratio (Runtime class dictionary)
- types.FloatType - **DECLARES_METHOD** -> types.FloatType.hex (Runtime class dictionary)
- types.FloatType - **DECLARES_METHOD** -> types.FloatType.is_integer (Runtime class dictionary)
- types.FloatType - **DECLARES_METHOD** -> types.FloatType.conjugate (Runtime class dictionary)
- types.ClassType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.DictionaryType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.get (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.keys (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.update (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.pop (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.has_key (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.viewkeys (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.popitem (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.copy (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.setdefault (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.viewitems (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.fromkeys (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.items (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.clear (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.viewvalues (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.values (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.itervalues (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.iterkeys (Runtime class dictionary)
- types.DictionaryType - **DECLARES_METHOD** -> types.DictionaryType.iteritems (Runtime class dictionary)
- types.InstanceType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.InstanceType - **DECLARES_METHOD** -> types.InstanceType.next (Runtime class dictionary)
- types.UnicodeType - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.upper (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.isnumeric (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.startswith (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.lstrip (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.rpartition (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.replace (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.isdigit (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.endswith (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.splitlines (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.expandtabs (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.strip (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.ljust (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.isdecimal (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.rjust (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.isalnum (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.rindex (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.capitalize (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.format (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.find (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.decode (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.isalpha (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.split (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.rstrip (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType._formatter_parser (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.translate (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.istitle (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.index (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.swapcase (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.islower (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.zfill (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.rsplit (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.encode (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.count (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.lower (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.join (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.center (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.partition (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.rfind (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.isspace (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType._formatter_field_name_split (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.title (Runtime class dictionary)
- types.UnicodeType - **DECLARES_METHOD** -> types.UnicodeType.isupper (Runtime class dictionary)
- types.SliceType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.SliceType - **DECLARES_METHOD** -> types.SliceType.indices (Runtime class dictionary)
- types.MethodType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.ComplexType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.ComplexType - **DECLARES_METHOD** -> types.ComplexType.conjugate (Runtime class dictionary)
- types.GeneratorType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.GeneratorType - **DECLARES_METHOD** -> types.GeneratorType.close (Runtime class dictionary)
- types.GeneratorType - **DECLARES_METHOD** -> types.GeneratorType.throw (Runtime class dictionary)
- types.GeneratorType - **DECLARES_METHOD** -> types.GeneratorType.send (Runtime class dictionary)
- types.GeneratorType - **DECLARES_METHOD** -> types.GeneratorType.next (Runtime class dictionary)
- types.LambdaType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.FunctionType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- types.NoneType - **INHERITS** -> __builtin__.object (Runtime class __bases__)