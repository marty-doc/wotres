# gui.doc_loaders.WindowsStoredDataLoader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.doc_loaders.WindowsStoredDataLoader
- **Objects:** 7
- **Updated:** 2026-12-02 11:04:57

## Objects

### gui.doc_loaders.WindowsStoredDataLoader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/WindowsStoredDataLoader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Settings", 
    "WindowsStoredDataLoader", 
    "absolute_import", 
    "base64compat", 
    "lmap", 
    "pickle"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.doc_loaders.WindowsStoredDataLoader.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### gui.doc_loaders.WindowsStoredDataLoader.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "flush", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mask, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.doc_loaders.WindowsStoredDataLoader.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Maps and Environment

## Relationships

- gui.doc_loaders.WindowsStoredDataLoader - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- gui.doc_loaders.WindowsStoredDataLoader - **IMPORTS** -> Settings (Runtime module namespace reference)
- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader - **DECLARES_METHOD** -> gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.load (Runtime class dictionary)
- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader - **DECLARES_METHOD** -> gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.flush (Runtime class dictionary)
- gui.doc_loaders.WindowsStoredDataLoader - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)