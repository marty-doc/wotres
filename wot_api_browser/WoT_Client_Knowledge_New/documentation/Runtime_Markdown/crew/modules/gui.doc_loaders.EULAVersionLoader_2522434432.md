# gui.doc_loaders.EULAVersionLoader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.doc_loaders.EULAVersionLoader
- **Objects:** 7
- **Updated:** 2026-12-02 11:04:57

## Objects

### gui.doc_loaders.EULAVersionLoader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/EULAVersionLoader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EULAVersionLoader", 
    "ResMgr", 
    "SoftException", 
    "VERSION_FILE_PATH", 
    "VERSION_TAG", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.EULAVersionLoader.EULAVersionLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "loadXMLVersion", 
    "xmlVersion"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.EULAVersionLoader.EULAVersionLoader.loadXMLVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.EULAVersionLoader.EULAVersionLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.EULAVersionLoader.EULAVersionLoader.xmlVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.doc_loaders.EULAVersionLoader.EULAVersionLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.EULAVersionLoader.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.EULAVersionLoader.VERSION_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../version.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.doc_loaders.EULAVersionLoader.VERSION_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

showLicense

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.doc_loaders.EULAVersionLoader - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.doc_loaders.EULAVersionLoader.EULAVersionLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.EULAVersionLoader.EULAVersionLoader - **DECLARES_PROPERTY** -> gui.doc_loaders.EULAVersionLoader.EULAVersionLoader.xmlVersion (Runtime property descriptor)
- gui.doc_loaders.EULAVersionLoader.EULAVersionLoader - **DECLARES_METHOD** -> gui.doc_loaders.EULAVersionLoader.EULAVersionLoader.loadXMLVersion (Runtime class dictionary)
- gui.doc_loaders.EULAVersionLoader.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)