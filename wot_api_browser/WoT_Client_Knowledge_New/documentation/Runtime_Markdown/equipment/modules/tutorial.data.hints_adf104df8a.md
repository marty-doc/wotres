# tutorial.data.hints

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.data.hints
- **Objects:** 29
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.data.hints

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/data/hints.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HintProps", 
    "HintsData", 
    "absolute_import", 
    "defaultdict", 
    "namedtuple", 
    "viewvalues"
  ]
}

### tutorial.data.hints.HintProps

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HintProps(uniqueID, hintID, itemID, text, hasBox, arrow, padding, updateRuntime, hideImmediately, checkViewArea)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arrow", 
    "checkViewArea", 
    "hasBox", 
    "hideImmediately", 
    "hintID", 
    "itemID", 
    "padding", 
    "text", 
    "uniqueID", 
    "updateRuntime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### tutorial.data.hints.HintProps._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HintProps object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HintProps object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.arrow

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.checkViewArea

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

**Additional Topics:** User Interface

### tutorial.data.hints.HintProps.hasBox

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.hideImmediately

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.hintID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.itemID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.padding

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.text

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

**Additional Topics:** Localization and Text

### tutorial.data.hints.HintProps.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintProps.updateRuntime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.data.hints.HintProps"
}

### tutorial.data.hints.HintsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_delHints", 
    "addHint", 
    "getGuiFilePath", 
    "getHints", 
    "getHintsCount", 
    "hintsForItem", 
    "markAsShown", 
    "markHintsAsShown", 
    "setGuiFilePath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.hints.HintsData._delHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hintsList, ids)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.addHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.getGuiFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

**Additional Topics:** File System and Packages

### tutorial.data.hints.HintsData.getHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.getHintsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.hintsForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.markAsShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID, hintID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.markHintsAsShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

### tutorial.data.hints.HintsData.setGuiFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.HintsData"
}

**Additional Topics:** File System and Packages

### tutorial.data.hints.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### tutorial.data.hints.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.hints.defaultdict"
}

### tutorial.data.hints.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tutorial.data.hints.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- tutorial.data.hints.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- tutorial.data.hints.defaultdict - **DECLARES_METHOD** -> tutorial.data.hints.defaultdict.copy (Runtime class dictionary)
- tutorial.data.hints.HintsData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData.addHint (Runtime class dictionary)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData.markHintsAsShown (Runtime class dictionary)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData.getHintsCount (Runtime class dictionary)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData.getGuiFilePath (Runtime class dictionary)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData._delHints (Runtime class dictionary)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData.hintsForItem (Runtime class dictionary)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData.getHints (Runtime class dictionary)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData.setGuiFilePath (Runtime class dictionary)
- tutorial.data.hints.HintsData - **DECLARES_METHOD** -> tutorial.data.hints.HintsData.markAsShown (Runtime class dictionary)
- tutorial.data.hints.HintProps - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.itemID (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_METHOD** -> tutorial.data.hints.HintProps._make (Runtime class dictionary)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.text (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.hasBox (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.padding (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_METHOD** -> tutorial.data.hints.HintProps._replace (Runtime class dictionary)
- tutorial.data.hints.HintProps - **DECLARES_METHOD** -> tutorial.data.hints.HintProps._asdict (Runtime class dictionary)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.uniqueID (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.hideImmediately (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.hintID (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.updateRuntime (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.arrow (Runtime property descriptor)
- tutorial.data.hints.HintProps - **DECLARES_PROPERTY** -> tutorial.data.hints.HintProps.checkViewArea (Runtime property descriptor)