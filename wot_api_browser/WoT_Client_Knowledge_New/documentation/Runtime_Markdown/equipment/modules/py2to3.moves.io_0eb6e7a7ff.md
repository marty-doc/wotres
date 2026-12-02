# py2to3.moves.io

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/py2to3.moves.io
- **Objects:** 36
- **Updated:** 2026-12-02 11:22:31

## Objects

### py2to3.moves.io

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/py2to3/moves/io.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BytesIO", 
    "FastBytesIO", 
    "FastStringIO", 
    "PY3", 
    "StringIO", 
    "absolute_import"
  ]
}

### py2to3.moves.io.BytesIO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BytesIO([buffer]) -> object

Create a buffered I/O implementation using an in-memory bytes
buffer, ready for reading and writing.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "close", 
    "closed", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "read1", 
    "readable", 
    "readinto", 
    "readline", 
    "readlines", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write", 
    "writelines"
  ], 
  "bases": [
    "_io._BufferedIOBase"
  ]
}

### py2to3.moves.io.BytesIO.close

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

close() -> None.  Disable all I/O operations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

**Additional Topics:** Missions and Objectives

### py2to3.moves.io.BytesIO.flush

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flush() -> None.  Does nothing.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getvalue() -> bytes.

Retrieve the entire contents of the BytesIO object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.isatty

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isatty() -> False.

Always returns False since BytesIO objects are not connected
to a tty-like device.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

read([size]) -> read at most size bytes, returned as a string.

If the size argument is negative, read until EOF is reached.
Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.read1

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

read1(size) -> read at most size bytes, returned as a string.

If the size argument is negative or omitted, read until EOF is reached.
Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.readable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readable() -> bool. Returns True if the IO object can be read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.readinto

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readinto(b) -> int.  Read up to len(b) bytes into b.

Returns number of bytes read (0 for EOF), or None if the object
is set not to block and has no data to read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readline([size]) -> next line from the file, as a string.

Retain newline.  A non-negative size argument limits the maximum
number of bytes to return (an incomplete line may be returned then).
Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.readlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readlines([size]) -> list of strings, each a line from the file.

Call readline() repeatedly and return a list of the lines so read.
The optional size argument, if given, is an approximate bound on the
total number of bytes in the lines returned.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

**Additional Topics:** Client-Server Communication

### py2to3.moves.io.BytesIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

seek(pos[, whence]) -> int.  Change stream position.

Seek to byte offset pos relative to position indicated by whence:
     0  Start of stream (the default).  pos should be >= 0;
     1  Current position - pos may be negative;
     2  End of stream - pos usually negative.
Returns the new absolute position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.seekable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

seekable() -> bool. Returns True if the IO object can be seeked.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.tell

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tell() -> current file position, an integer

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

truncate([size]) -> int.  Truncate the file to at most size bytes.

Size defaults to the current file position, as returned by tell().
The current file position is unchanged.  Returns the new size.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.writable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writable() -> bool. Returns True if the IO object can be written.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(bytes) -> int.  Write bytes to file.

Return the number of bytes written.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

### py2to3.moves.io.BytesIO.writelines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writelines(sequence_of_strings) -> None.  Write strings to the file.

Note that newlines are not added.  The sequence can be any iterable
object producing strings. This is equivalent to calling write() for
each string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.BytesIO"
}

**Additional Topics:** Client-Server Communication

### py2to3.moves.io.FastBytesIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.io.FastStringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.io.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### py2to3.moves.io.StringIO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Text I/O implementation using an in-memory buffer.

The initial_value argument sets the value of object.  The newline
argument is like the one of TextIOWrapper's constructor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "close", 
    "closed", 
    "getvalue", 
    "line_buffering", 
    "newlines", 
    "next", 
    "read", 
    "readable", 
    "readline", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write"
  ], 
  "bases": [
    "_io._TextIOBase"
  ]
}

**Additional Topics:** Localization and Text

### py2to3.moves.io.StringIO.close

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Close the IO object. Attempting any further operation after the
object is closed will raise a ValueError.

This method has no effect if the file is already closed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

**Additional Topics:** Visual Effects, Missions and Objectives

### py2to3.moves.io.StringIO.getvalue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Retrieve the entire contents of the object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Read at most n characters, returned as a string.

If the argument is negative or omitted, read until EOF
is reached. Return an empty string at EOF.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.readable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readable() -> bool. Returns True if the IO object can be read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.readline

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Read until newline or EOF.

Returns an empty string if EOF is hit immediately.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

**Additional Topics:** Damage and Destruction

### py2to3.moves.io.StringIO.seek

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Change stream position.

Seek to character offset pos relative to position indicated by whence:
    0  Start of stream (the default).  pos should be >= 0;
    1  Current position - pos must be 0;
    2  End of stream - pos must be 0.
Returns the new absolute position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.seekable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

seekable() -> bool. Returns True if the IO object can be seeked.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.tell

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Tell the current file position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.truncate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Truncate size to pos.

The pos argument defaults to the current file position, as
returned by tell().  The current file position is unchanged.
Returns the new absolute position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.writable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writable() -> bool. Returns True if the IO object can be written.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

### py2to3.moves.io.StringIO.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Write string to file.

Returns the number of characters written, which is always equal to
the length of the string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "py2to3.moves.io.StringIO"
}

## Relationships

- py2to3.moves.io.StringIO - **INHERITS** -> _io._TextIOBase (Runtime class __bases__)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.writable (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.truncate (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.read (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.readable (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.next (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.write (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.seekable (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.close (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.readline (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.getvalue (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.seek (Runtime class dictionary)
- py2to3.moves.io.StringIO - **DECLARES_METHOD** -> py2to3.moves.io.StringIO.tell (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **INHERITS** -> _io._BufferedIOBase (Runtime class __bases__)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.isatty (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.truncate (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.read (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.readlines (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.getvalue (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.writable (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.flush (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.seekable (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.close (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.seek (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.readline (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.read1 (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.writelines (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.readinto (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.readable (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.next (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.write (Runtime class dictionary)
- py2to3.moves.io.BytesIO - **DECLARES_METHOD** -> py2to3.moves.io.BytesIO.tell (Runtime class dictionary)