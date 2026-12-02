# gui.doc_loaders.manual_xml_data_reader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.doc_loaders.manual_xml_data_reader
- **Objects:** 13
- **Updated:** 2026-12-02 11:04:58

## Objects

### gui.doc_loaders.manual_xml_data_reader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/manual_xml_data_reader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "MANUAL_TEMPLATES", 
    "ManualPageTypes", 
    "R", 
    "_CHAPTERS_DATA_PATH", 
    "_CHAPTERS_LIST_XML", 
    "_MANUAL_LESSON_TEMPLATES", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "getChapterData", 
    "getChapters", 
    "getChaptersIndexesList", 
    "getPagesIndexesList", 
    "itertools", 
    "logging", 
    "makeTooltip", 
    "resource_helper", 
    "translation"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader.MANUAL_TEMPLATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HINTS", 
    "MAPS_TRAINING", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader.ManualPageTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HINTS_PAGE", 
    "MAPS_TRAINING_PAGE", 
    "VIDEO_PAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.doc_loaders.manual_xml_data_reader._CHAPTERS_DATA_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/manual/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.doc_loaders.manual_xml_data_reader._CHAPTERS_LIST_XML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chapters_list.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.doc_loaders.manual_xml_data_reader.getChapterData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader.getChapters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filterFunction)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader.getChaptersIndexesList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filterFunction)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader.getPagesIndexesList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filterFunction)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.manual_xml_data_reader.translation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- gui.doc_loaders.manual_xml_data_reader - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.doc_loaders.manual_xml_data_reader.ManualPageTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.manual_xml_data_reader - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.doc_loaders.manual_xml_data_reader.MANUAL_TEMPLATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.manual_xml_data_reader - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.doc_loaders.manual_xml_data_reader - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.doc_loaders.manual_xml_data_reader - **IMPORTS** -> resource_helper (Runtime module namespace reference)