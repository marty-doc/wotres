# future.moves.pickle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.moves.pickle
- **Objects:** 15
- **Updated:** 2026-12-02 10:59:59

## Objects

### future.moves.pickle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/moves/pickle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BadPickleGet", 
    "HIGHEST_PROTOCOL", 
    "PY3", 
    "PickleError", 
    "Pickler", 
    "PicklingError", 
    "UnpickleableError", 
    "Unpickler", 
    "UnpicklingError", 
    "absolute_import", 
    "compatible_formats", 
    "dump", 
    "dumps", 
    "format_version", 
    "load", 
    "loads"
  ]
}

### future.moves.pickle.BadPickleGet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "cPickle.UnpicklingError"
  ]
}

### future.moves.pickle.HIGHEST_PROTOCOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Networking and Protocols

### future.moves.pickle.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### future.moves.pickle.PickleError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### future.moves.pickle.Pickler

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

### future.moves.pickle.PicklingError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "cPickle.PickleError"
  ]
}

### future.moves.pickle.UnpickleableError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "cPickle.PicklingError"
  ]
}

### future.moves.pickle.Unpickler

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Unpickler(file) -- Create an unpickler.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.moves.pickle.UnpicklingError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "cPickle.PickleError"
  ]
}

### future.moves.pickle.dump

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

dump(obj, file, protocol=0) -- Write an object in pickle format to the given file.

See the Pickler docstring for the meaning of optional argument proto.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Networking and Protocols

### future.moves.pickle.dumps

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

dumps(obj, protocol=0) -- Return a string containing an object in pickle format.

See the Pickler docstring for the meaning of optional argument proto.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Networking and Protocols

### future.moves.pickle.format_version

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### future.moves.pickle.load

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

load(file) -- Load a pickle from the given file

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### future.moves.pickle.loads

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

loads(string) -- Load a pickle from the given string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- future.moves.pickle.PicklingError - **INHERITS** -> cPickle.PickleError (Runtime class __bases__)
- future.moves.pickle.UnpicklingError - **INHERITS** -> cPickle.PickleError (Runtime class __bases__)
- future.moves.pickle.UnpickleableError - **INHERITS** -> cPickle.PicklingError (Runtime class __bases__)
- future.moves.pickle.BadPickleGet - **INHERITS** -> cPickle.UnpicklingError (Runtime class __bases__)
- future.moves.pickle.PickleError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)