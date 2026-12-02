# tutorial.data.descriptor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.data.descriptor
- **Objects:** 10
- **Updated:** 2026-12-02 11:23:08

## Objects

### tutorial.data.descriptor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/data/descriptor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DescriptorData"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addChapter", 
    "getChapter", 
    "getGuiFilePath", 
    "getInitialChapterID", 
    "getNextChapterID", 
    "isChapterInitial", 
    "setGuiFilePath", 
    "setInitialChapterID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData.addChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData.getChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData.getGuiFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

**Additional Topics:** File System and Packages, Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData.getInitialChapterID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData.getNextChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData.isChapterInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter, completed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData.setGuiFilePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

**Additional Topics:** File System and Packages, Python API and Object Model, XML and Game Configuration

### tutorial.data.descriptor.DescriptorData.setInitialChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

## Relationships

- tutorial.data.descriptor.DescriptorData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- tutorial.data.descriptor.DescriptorData - **DECLARES_METHOD** -> tutorial.data.descriptor.DescriptorData.getInitialChapterID (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData - **DECLARES_METHOD** -> tutorial.data.descriptor.DescriptorData.getNextChapterID (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData - **DECLARES_METHOD** -> tutorial.data.descriptor.DescriptorData.isChapterInitial (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData - **DECLARES_METHOD** -> tutorial.data.descriptor.DescriptorData.getGuiFilePath (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData - **DECLARES_METHOD** -> tutorial.data.descriptor.DescriptorData.addChapter (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData - **DECLARES_METHOD** -> tutorial.data.descriptor.DescriptorData.getChapter (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData - **DECLARES_METHOD** -> tutorial.data.descriptor.DescriptorData.setGuiFilePath (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData - **DECLARES_METHOD** -> tutorial.data.descriptor.DescriptorData.setInitialChapterID (Runtime class dictionary)