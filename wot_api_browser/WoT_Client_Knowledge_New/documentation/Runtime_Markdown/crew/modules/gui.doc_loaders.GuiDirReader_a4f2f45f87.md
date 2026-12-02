# gui.doc_loaders.GuiDirReader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.doc_loaders.GuiDirReader
- **Objects:** 5
- **Updated:** 2026-12-02 11:04:57

## Objects

### gui.doc_loaders.GuiDirReader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/doc_loaders/GuiDirReader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CURRENT_REALM", 
    "GuiDirReader", 
    "ResMgr", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiDirReader.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiDirReader.GuiDirReader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "SCALEFORM_STARTUP_VIDEO_MASK", 
    "SCALEFORM_STARTUP_VIDEO_PATH", 
    "VIDEO_EXTENSION", 
    "computeVideoParams", 
    "getAvailableIntroVideoFiles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiDirReader.GuiDirReader.computeVideoParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiDirReader.GuiDirReader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.doc_loaders.GuiDirReader.GuiDirReader.getAvailableIntroVideoFiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.doc_loaders.GuiDirReader.GuiDirReader"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.doc_loaders.GuiDirReader.GuiDirReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.GuiDirReader.GuiDirReader - **DECLARES_METHOD** -> gui.doc_loaders.GuiDirReader.GuiDirReader.computeVideoParams (Runtime class dictionary)
- gui.doc_loaders.GuiDirReader.GuiDirReader - **DECLARES_METHOD** -> gui.doc_loaders.GuiDirReader.GuiDirReader.getAvailableIntroVideoFiles (Runtime class dictionary)
- gui.doc_loaders.GuiDirReader - **IMPORTS** -> ResMgr (Runtime module namespace reference)