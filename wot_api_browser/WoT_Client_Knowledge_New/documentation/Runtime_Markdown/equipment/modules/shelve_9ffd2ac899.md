# shelve

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/shelve
- **Objects:** 21
- **Updated:** 2026-12-02 11:22:44

## Objects

### shelve

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/shelve.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BsdDbShelf", 
    "DbfilenameShelf", 
    "Pickler", 
    "Shelf", 
    "StringIO", 
    "Unpickler", 
    "UserDict", 
    "_ClosedDict", 
    "open"
  ]
}

### shelve.BsdDbShelf

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "first", 
    "last", 
    "next", 
    "previous", 
    "set_location"
  ], 
  "bases": [
    "shelve.Shelf"
  ]
}

### shelve.BsdDbShelf.first

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.BsdDbShelf.last

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.BsdDbShelf.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.BsdDbShelf.previous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.BsdDbShelf.set_location

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.BsdDbShelf"
}

### shelve.DbfilenameShelf

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "shelve.Shelf"
  ]
}

**Additional Topics:** Graphics and Rendering

### shelve.Pickler

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Pickler(file, protocol=0) -- Create a pickler.

This takes a file-like object for writing a pickle data stream.
The optional proto argument tells the pickler to use the given
protocol; supported protocols are 0, 1, 2.  The default
protocol is 0, to be backwards compatible.  (Protocol 0 is the
only protocol that can be written to a file opened in text
mode and read back successfully.  When using a protocol higher
than 0, make sure the file is opened in binary mode, both when
pickling and unpickling.)

Protocol 1 is more efficient than protocol 0; protocol 2 is
more efficient than protocol 1.

Specifying a negative protocol version selects the highest
protocol version supported.  The higher the protocol used, the
more recent the version of Python needed to read the pickle
produced.

The file parameter must have a write() method that accepts a single
string argument.  It can thus be an open file object, a StringIO
object, or any other custom object that meets this interface.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Localization and Text, Networking and Protocols

### shelve.Shelf

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "close", 
    "get", 
    "has_key", 
    "keys", 
    "sync"
  ], 
  "bases": [
    "UserDict.DictMixin"
  ]
}

### shelve.Shelf.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.Shelf"
}

### shelve.Shelf.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.Shelf"
}

### shelve.Shelf.has_key

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.Shelf"
}

### shelve.Shelf.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.Shelf"
}

### shelve.Shelf.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve.Shelf"
}

**Additional Topics:** Client-Server Communication

### shelve.StringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shelve.Unpickler

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Unpickler(file) -- Create an unpickler.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shelve._ClosedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "closed", 
    "keys"
  ], 
  "bases": [
    "UserDict.DictMixin"
  ]
}

### shelve._ClosedDict.closed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve._ClosedDict"
}

### shelve._ClosedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shelve._ClosedDict"
}

### shelve.open

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- shelve._ClosedDict - **INHERITS** -> UserDict.DictMixin (Runtime class __bases__)
- shelve._ClosedDict - **DECLARES_METHOD** -> shelve._ClosedDict.closed (Runtime class dictionary)
- shelve._ClosedDict - **DECLARES_METHOD** -> shelve._ClosedDict.keys (Runtime class dictionary)
- shelve.Shelf - **INHERITS** -> UserDict.DictMixin (Runtime class __bases__)
- shelve.Shelf - **DECLARES_METHOD** -> shelve.Shelf.get (Runtime class dictionary)
- shelve.Shelf - **DECLARES_METHOD** -> shelve.Shelf.sync (Runtime class dictionary)
- shelve.Shelf - **DECLARES_METHOD** -> shelve.Shelf.keys (Runtime class dictionary)
- shelve.Shelf - **DECLARES_METHOD** -> shelve.Shelf.has_key (Runtime class dictionary)
- shelve.Shelf - **DECLARES_METHOD** -> shelve.Shelf.close (Runtime class dictionary)
- shelve.BsdDbShelf - **INHERITS** -> shelve.Shelf (Runtime class __bases__)
- shelve.BsdDbShelf - **DECLARES_METHOD** -> shelve.BsdDbShelf.next (Runtime class dictionary)
- shelve.BsdDbShelf - **DECLARES_METHOD** -> shelve.BsdDbShelf.last (Runtime class dictionary)
- shelve.BsdDbShelf - **DECLARES_METHOD** -> shelve.BsdDbShelf.set_location (Runtime class dictionary)
- shelve.BsdDbShelf - **DECLARES_METHOD** -> shelve.BsdDbShelf.previous (Runtime class dictionary)
- shelve.BsdDbShelf - **DECLARES_METHOD** -> shelve.BsdDbShelf.first (Runtime class dictionary)
- shelve - **IMPORTS** -> UserDict (Runtime module namespace reference)
- shelve.DbfilenameShelf - **INHERITS** -> shelve.Shelf (Runtime class __bases__)